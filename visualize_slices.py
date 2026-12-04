
from mri_slice_extractor import (
    extract_2d_slices,
    display_mri_volume,
    display_slice_grid,
    display_mri_slice
)

# Assume preprocessed_volume is already available
# as a 3D NumPy array.

# Step 1: Visualize the original 3D MRI volume
display_mri_volume(
    preprocessed_volume,
    slice_axis=2,
    num_slices=9
)

# Step 2: Extract 2D slices
slices = extract_2d_slices(
    volume=preprocessed_volume,
    slice_axis=2,
    normalize=True,
    skip_empty=True
)

# Step 3: Visualize extracted slices
display_slice_grid(
    slices,
    num_slices=9
)

# Step 4: Display an individual slice
if len(slices) > 10:
    display_mri_slice(
        slices[10],
        title="Individual MRI Slice"
    )
