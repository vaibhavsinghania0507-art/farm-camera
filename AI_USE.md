# How I used AI

**Tool:** Claude

**What it did**

- Wrote most of the code in `notebook.ipynb` and `inference.py`, including the CNN, the training and the recording rule
- Noticed that the first final model missed 88% of unfamiliar animals, and designed experiment E to fix it
- Drafted the README and this file

**What I did**

- Chose the setting for needless recordings (5%)
- Ran the training in Google Colab, both times, and reported the errors
- Read the results and checked the files
- Made edits to the code in `notebook.ipynb` and `inference.py`
- Suggested the datasets, the animals and the experiments

**How it was checked**

- The notebook checks the parameter, file size and MAC limits itself
- `inference.py` was run on two test pictures

**A mistake along the way**

- Claude first picked a network (MobileNetV2, width 0.35) that has no published pretrained weights, so the notebook stopped with an error. We switched to width 0.5.
