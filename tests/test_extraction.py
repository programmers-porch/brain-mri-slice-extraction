
import numpy as np
import pytest
from PIL import Image

from mri_slice_extractor import extract_2d_slices


def test_extract_slices_correct_count():
    volume = np.ones((64, 64, 10), dtype=np.float32)

    slices = extract_2d_slices(
        volume,
        slice_axis=2,
        normalize=False,
        skip_empty=False
    )

    assert len(slices) == 10


def test_extract_slices_correct_shape():
    volume = np.ones((64, 64, 10), dtype=np.float32)

    slices = extract_2d_slices(
        volume,
        slice_axis=2,
        normalize=False,
        skip_empty=False
    )

    assert slices[0].shape == (64, 64)


def test_extract_slices_different_axis():
    volume = np.ones((20, 30, 40), dtype=np.float32)

    slices = extract_2d_slices(
        volume,
        slice_axis=0,
        normalize=False,
        skip_empty=False
    )

    assert len(slices) == 20
    assert slices[0].shape == (30, 40)


def test_skip_empty_slices():
    volume = np.zeros((32, 32, 5), dtype=np.float32)

    volume[:, :, 2] = 1

    slices = extract_2d_slices(
        volume,
        slice_axis=2,
        normalize=False,
        skip_empty=True
    )

    assert len(slices) == 1


def test_invalid_volume_dimension():
    volume = np.ones((64, 64), dtype=np.float32)

    with pytest.raises(ValueError):
        extract_2d_slices(volume)


def test_invalid_slice_axis():
    volume = np.ones((32, 32, 10), dtype=np.float32)

    with pytest.raises(ValueError):
        extract_2d_slices(volume, slice_axis=3)


def test_saved_png_slices(tmp_path):
    volume = np.ones((32, 32, 4), dtype=np.float32)

    slices = extract_2d_slices(
        volume,
        slice_axis=2,
        output_dir=str(tmp_path),
        filename_prefix="test",
        normalize=False,
        skip_empty=False
    )

    saved_files = list(tmp_path.glob("*.png"))

    assert len(slices) == 4
    assert len(saved_files) == 4

    image = Image.open(saved_files[0])

    assert image.size == (32, 32)
