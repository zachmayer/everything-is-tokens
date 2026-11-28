# blackbox-bpb

Estimate closed models' pretraining loss (bits per byte) from black-box API calls, calibrated well enough to trust.

Starting point: the [Anpaure Pretraining Index](https://github.com/anpaure/pretraining-index) (ANPI). Models rank one real text continuation against seven decoys; ranking skill is mapped to log-BPB through models whose loss is known.

## To-do

- Step 0: refit ANPI's archived traces with a lab random effect; which cross-lab gaps survive? ($0, no API calls)
