"""Decide whether the farm camera should record.

Usage: python inference.py photo.jpg
"""
import json
import sys
from pathlib import Path

import numpy as np
import timm
import torch
from PIL import Image, ImageOps
from safetensors.torch import load_file

HERE = Path(__file__).resolve().parent
MEAN = torch.tensor([0.485, 0.456, 0.406]).view(1, 3, 1, 1)
STD = torch.tensor([0.229, 0.224, 0.225]).view(1, 3, 1, 1)


def prepare(image, size=128):
    """Any picture -> a size x size x 3 array of bytes."""
    image = ImageOps.exif_transpose(image).convert("RGB")
    return np.asarray(image.resize((size, size), Image.BILINEAR), dtype=np.uint8)


def to_input(array):
    """Bytes -> the numbers the network expects."""
    x = torch.from_numpy(array.copy()).permute(2, 0, 1)[None].float() / 255
    return (x - MEAN) / STD


def load(folder=HERE):
    config = json.loads((Path(folder) / "config.json").read_text())
    model = timm.create_model(config["architecture"], pretrained=False, num_classes=config["outputs"])
    model.load_state_dict(load_file(str(Path(folder) / "model.safetensors")))
    return model.eval(), config


@torch.inference_mode()
def predict(image, model, config):
    scores = model(to_input(prepare(image, config["image_size"]))).softmax(1)[0]
    # The last output means "some other animal". Only the familiar ones count as confidence.
    confidence, index = scores[:len(config["classes"])].max(0)
    familiar = confidence.item() >= config["threshold"]
    return {
        "prediction": config["classes"][index] if familiar else "unfamiliar",
        "confidence": round(confidence.item(), 4),
        "decision": "skip" if familiar else "record",
    }


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python inference.py photo.jpg")
    print(json.dumps(predict(Image.open(sys.argv[1]), *load()), indent=2))
