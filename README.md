# Small enough: a farm camera that knows what it doesn't know

A farm camera takes one picture when something moves. If the model is sure it shows a familiar animal, the camera skips. If not, it records and alerts the farmer. It runs offline on a CPU.

- **Familiar (8):** butterfly, cat, chicken, cow, dog, horse, sheep, squirrel
- **Unfamiliar, used only in the final test (2):** elephant, spider

## Results

| Measure | Version 1, from scratch (A) | Pretrained (D) | Final model (E) | Limit |
|---|---|---|---|---|
| Parameters | 98,472 | 697,928 | **699,209** | 1,000,000 |
| Weights file | 0.38 MiB | 2.76 MiB | **2.76 MiB** | 5 MiB |
| MACs per image | 63.7 M | 31.3 M | **31.3 M** | 100 M |
| CPU time per image | 6.0 ms | 8.3 ms | **12.4 ms** | |
| Test accuracy | 59.9% | 88.5% | **88.8%** | |
| Test macro F1 | 0.592 | 0.884 | **0.887** | |
| Familiar animals recorded needlessly | 5.0% | 4.8% | **5.1%** | |
| Unfamiliar animals missed | 90.4% | 88.2% | **42.6%** | |
| Missed: elephant | 89.2% | 85.2% | **57.6%** | |
| Missed: spider | 91.3% | 90.8% | **29.7%** | |

CPU time was measured on a Google Colab machine and changes from run to run. D and E are almost the same network.

![Training curves](curves.png)

## Data

| Dataset | Used for |
|---|---|
| [Rapidata/Animals-10](https://huggingface.co/datasets/Rapidata/Animals-10), a re-checked version of [Animals-10](https://www.kaggle.com/datasets/alessiocorrado99/animals10) | Familiar animals, and the final test on elephants and spiders |
| [animal-wildlife](https://huggingface.co/datasets/lucabaggi/animal-wildlife), 90 kinds of animal | Examples of "some other animal", for the final model only |

There are about 1,200 pictures of each familiar animal, split 70/15/15 into training, validation and test. Duplicates are removed first. `split.csv` lists where every picture went. Elephants and spiders were never used for training or for choosing the threshold.

**Why these animals?** Cows, horses, sheep, chickens, dogs and cats live on farms. Butterflies and squirrels are harmless visitors that could also set off the camera. An elephant getting through a fence is a real problem for farmers in India, so it is a good stranger to test with. A spider is a very different kind of animal.

## How it decides

The model has nine answers: the eight familiar animals and "some other animal". Its confidence is the highest score among the familiar eight. Below **0.40**, it records.

That threshold comes from familiar validation pictures only. It is the value that about 5% of them fall below. I chose 5% because the farmer's card was already full of the same cow. The price is that more strangers are missed than with a looser setting.

## What changed, one thing at a time

| Experiment | The one change | Validation accuracy | What happened |
|---|---|---|---|
| A | A four-block CNN from scratch | about 59% | The starting point |
| B | + batch normalisation | about 69% | The best of the from-scratch models |
| C | + augmentation | about 61% | Worse. Training accuracy fell too, so this small network was struggling to learn, not memorising |
| D | Pretrained MobileNetV2 (width 0.5) | about 86% | Much better at naming animals, but just as bad with strangers |
| E | + 66 other species to learn from | about 87% | The same accuracy, and about half as many missed strangers |

**Why E was needed.** D was the final model at first, and it missed 88% of unfamiliar animals. It had only ever seen eight animals, so it put every picture into one of eight boxes, often with 100% confidence. E learns that other animals exist. Because that first test was seen before E was made, the final result is a second look at the test animals, not a first one.

## Mistakes

Top row: recorded for nothing. Middle: strangers it missed. Bottom: familiar animals with the wrong name.

![Mistakes](mistakes.png)

- **Recorded for nothing:** the first picture is a horse, but it shows only its side, its tail and a rider's leg. There is no head or outline to recognise.
- **Missed:** the spider on yellow flowers was called a butterfly with 100% confidence. Butterflies are often photographed on flowers, so the model may be using the background and not only the animal.

## In dim light

| Light | Accuracy | Recorded needlessly | Unfamiliar missed |
|---|---|---|---|
| 100% | 88.8% | 5.1% | 42.6% |
| 60% | 88.4% | 5.0% | 39.0% |
| 40% | 88.8% | 5.9% | 36.7% |
| 20% | 85.9% | 11.7% | 27.3% |
| 10% | 74.4% | 35.0% | 11.2% |

Down to 40% light, little changes. In near darkness the model becomes unsure and records more. That fills the card, but it is the safer way to fail. These are daytime photos made darker, not real night pictures.

## Run it

    pip install -r requirements.txt
    python inference.py examples/cow.png

```json
{
  "prediction": "Cow",
  "confidence": 0.9954,
  "decision": "skip"
}
```

After installing, no internet is needed. To train again, open `notebook.ipynb` in Google Colab, choose a T4 GPU and run all the cells.

## Limits

- It still misses about four in ten strangers, and more than half of the elephants.
- It was tested on ordinary photos, not on pictures from a real farm camera.
- Next, I would add many more kinds of other animals and real night pictures.

How AI was used: [AI_USE.md](AI_USE.md)
