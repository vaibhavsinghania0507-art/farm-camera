| Measure | Version 1 (A) | Pretrained (D) | Final model (E) |
|---|---|---|---|
| Parameters | 98,472 | 697,928 | 699,209 |
| Weights file (MiB) | 0.38 | 2.76 | 2.76 |
| MACs (million) | 63.7 | 31.3 | 31.3 |
| CPU time per image (ms) | 6.0 | 8.3 | 12.4 |
| Test accuracy | 59.9% | 88.5% | 88.8% |
| Test macro F1 | 0.592 | 0.884 | 0.887 |
| Familiar animals recorded needlessly | 5.0% | 4.8% | 5.1% |
| Unfamiliar animals missed | 90.4% | 88.2% | 42.6% |
| Missed: Elephant | 89.2% | 85.2% | 57.6% |
| Missed: Spider | 91.3% | 90.8% | 29.7% |
| Familiar vs unfamiliar AUROC | 0.627 | 0.718 | 0.913 |

| Light | Accuracy | Recorded needlessly | Unfamiliar missed |
|---|---|---|---|
| 100% | 88.8% | 5.1% | 42.6% |
| 60% | 88.4% | 5.0% | 39.0% |
| 40% | 88.8% | 5.9% | 36.7% |
| 20% | 85.9% | 11.7% | 27.3% |
| 10% | 74.4% | 35.0% | 11.2% |
