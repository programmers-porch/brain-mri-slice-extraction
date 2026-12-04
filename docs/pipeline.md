
# MRI Preprocessing and Slice Extraction Pipeline

## 1. Overview

This project provides a reusable Python module for
extracting 2D slices from preprocessed 3D brain MRI
volumes.

The extracted 2D images can be used as input for
CNN-based brain tumor classification models such as
ResNet-50, EfficientNet, and DenseNet.

## 2. Pipeline

The processing workflow is:

1. Load the MRI volume.
2. Apply MRI preprocessing.
3. Pass the preprocessed volume to the extraction
   function.
4. Extract 2D slices along the selected axis.
5. Normalize slice intensities.
6. Optionally remove empty slices.
7. Optionally save slices as PNG images.
8. Resize and normalize images for the CNN.
9. Pass images to the model.

## 3. Function

The main function is:

```python
extract_2d_slices(
    volume,
    slice_axis=2,
    output_dir=None,
    filename_prefix="slice",
    normalize=True,
    skip_empty=True
)
```

## 4. Parameters

### volume

A preprocessed 3D NumPy MRI volume.

### slice_axis

The axis along which slices are extracted.

- 0: first axis
- 1: second axis
- 2: third axis

### output_dir

Optional directory for saving extracted slices.

### filename_prefix

Prefix used for generated PNG filenames.

### normalize

Applies intensity normalization to the volume.

### skip_empty

Skips slices containing only zero values.

## 5. Output

The function returns a list of 2D NumPy arrays.

When output_dir is provided, slices are saved as
PNG images.

## 6. Integration with ResNet-50

The extracted images can be resized to 224 x 224
and converted into tensors using torchvision
transforms.

Example:

```python
from torchvision import transforms

image_transform = transforms.Compose([
    transforms.ToPILImage(),
    transforms.Resize((224, 224)),
    transforms.ToTensor()
])
```

The resulting tensor can be passed to a
ResNet-50 model.

## 7. Data Leakage Prevention

Slices originating from the same MRI volume
should remain in the same dataset split.

A patient-level or volume-level split should be
performed before creating training and validation
samples.

Randomly splitting individual slices can cause
data leakage and overestimate model performance.

## 8. Limitations

- The module expects a 3D NumPy array.
- It does not perform MRI registration.
- It does not perform skull stripping.
- It does not perform orientation correction.
- It does not convert a 2D CNN into a 3D CNN.
- The quality of extracted slices depends on the
  input preprocessing and MRI volume.

## 9. Intended Application

This module is designed as a preprocessing
component for brain MRI classification research
and educational deep learning projects.
