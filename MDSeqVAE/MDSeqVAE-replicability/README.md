Source code for [Maximal Divergence Sequential Autoencoder for Binary Software Vulnerability Detection ](https://openreview.net/forum?id=ByloIiCqYQ) at ICLR 2019

# Environment preparation
- Python >= 3.5
- Tensorflow >= 1.12

# Usage:
Run `python <model>.py <dataset>` where:
+ `model` in `[RNNR, Para2Vec, MDRKL, MDRWS, RNNC, VulDeePeck, SeqVAEC, MDCKL, MDCWS]`
+ `dataset` in `[All, Window, Ubuntu]`

For example: `python MDCWS.py All`
___________________________________________________________________
This software is licensed under CSIRO GPLv3 License v2.0
___________________________________________________________________

# Reproducibility

To run our reproducibility experiment, run "python MDCWS.py ubuntu" directly

If you want to try your own dataset, the process is the same as the one in Tool6

Our replicability experiment results can be found in "reproducibility.txt"