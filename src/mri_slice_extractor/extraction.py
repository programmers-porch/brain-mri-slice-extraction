
import os
import numpy as np
from PIL import Image


def extract_2d_slices(
    volume,
    slice_axis=2,
    output_dir=None,
    filename_prefix="slice",
    normalize=True,
    skip_empty=True
):
    """
    Extract 2D slices from a preprocessed 3D MRI volume.

    Parameters
    ----------
    volume : numpy.ndarray
        Preprocessed 3D MRI volume.
    slice_axis : int
        Axis along which slices are extracted.
    output_dir : str, optional
        Directory to save extracted PNG slices.
    filename_prefix : str
        Prefix for saved slice filenames.
    normalize : bool
        Normalize image intensities to 0-255.
    skip_empty : bool
        Skip slices containing only zero values.

    Returns
    -------
    list
        List of extracted 2D NumPy arrays.
    """

    volume = np.asarray(volume)

    if volume.ndim != 3:
        raise ValueError(
            f"Expected a 3D volume, got {volume.ndim}D"
        )

    if slice_axis not in (0, 1, 2):
        raise ValueError("slice_axis must be 0, 1, or 2")

    volume = np.moveaxis(volume, slice_axis, 0)

    volume = np.nan_to_num(
        volume,
        nan=0.0,
        posinf=0.0,
        neginf=0.0
    ).astype(np.float32)

    if normalize:
        nonzero = volume[volume != 0]

        if nonzero.size > 0:
            low, high = np.percentile(
                nonzero, [1, 99]
            )

            if high > low:
                volume = np.clip(volume, low, high)
                volume = (volume - low) / (high - low)
                volume *= 255.0
            else:
                volume = np.zeros_like(volume)

    volume = np.clip(volume, 0, 255).astype(np.uint8)

    if output_dir is not None:
        os.makedirs(output_dir, exist_ok=True)

    extracted_slices = []

    for index, slice_2d in enumerate(volume):

        if skip_empty and not np.any(slice_2d):
            continue

        extracted_slices.append(slice_2d)

        if output_dir is not None:
            image = Image.fromarray(slice_2d)

            image.save(
                os.path.join(
                    output_dir,
                    f"{filename_prefix}_{index:04d}.png"
                )
            )

    return extracted_slices
