
from mri_slice_extractor import extract_2d_slices
from mri_slice_extractor.mat_loader import load_mat_volume

# Load preprocessed MRI volume
volume = load_mat_volume(
    mat_path="data/patient_001.mat",
    variable_name="volume"
)

# Extract and save 2D slices
slices = extract_2d_slices(
    volume=volume,
    slice_axis=2,
    output_dir="output/patient_001",
    filename_prefix="mri"
)

print("Number of slices:", len(slices))
print("Slice shape:", slices[0].shape)
