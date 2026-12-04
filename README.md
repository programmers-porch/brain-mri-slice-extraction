
# 3D MRI to 2D Slice Extraction

A reusable Python utility for extracting 2D slices
from preprocessed 3D brain MRI volumes stored in
NumPy arrays or MATLAB .mat files.

## Features

- 3D MRI volume to 2D slice extraction
- Configurable slice axis
- MRI intensity normalization
- Empty-slice filtering
- Optional PNG image saving
- Reusable Python function
- Compatible with 2D CNN preprocessing pipelines

## Installation

```bash
git clone https://github.com/YOUR_USERNAME/brain-mri-slice-extraction.git

cd brain-mri-slice-extraction

pip install -r requirements.txt
```

## Usage

```python
from mri_slice_extractor import extract_2d_slices

slices = extract_2d_slices(
    volume=preprocessed_volume,
    slice_axis=2
)
```

## Example

See `examples/extract_from_mat.py`.

## Applications

This utility can be used as a preprocessing
component before training 2D CNN models such
as ResNet, EfficientNet, and DenseNet.

## Dataset

MRI datasets are not included in this repository.
Users must provide their own dataset and comply
with its license and usage conditions.

