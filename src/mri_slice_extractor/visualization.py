
import numpy as np
import matplotlib.pyplot as plt


def display_mri_slice(slice_2d, title="MRI Slice", cmap="gray"):
    """
    Display a single 2D MRI slice.

    Parameters
    ----------
    slice_2d : numpy.ndarray
        2D MRI image.
    title : str
        Title of the image.
    cmap : str
        Matplotlib colormap.
    """

    slice_2d = np.asarray(slice_2d)

    if slice_2d.ndim != 2:
        raise ValueError("Expected a 2D MRI slice.")

    plt.figure(figsize=(6, 6))
    plt.imshow(slice_2d, cmap=cmap)
    plt.title(title)
    plt.axis("off")
    plt.tight_layout()
    plt.show()


def display_mri_volume(
    volume,
    slice_axis=2,
    num_slices=9,
    cmap="gray"
):
    """
    Display evenly spaced slices from a 3D MRI volume.
    """

    volume = np.asarray(volume)

    if volume.ndim != 3:
        raise ValueError("Expected a 3D MRI volume.")

    if slice_axis not in (0, 1, 2):
        raise ValueError("slice_axis must be 0, 1, or 2.")

    volume = np.moveaxis(volume, slice_axis, 0)

    total_slices = volume.shape[0]

    indices = np.linspace(
        0,
        total_slices - 1,
        min(num_slices, total_slices),
        dtype=int
    )

    cols = 3
    rows = int(np.ceil(len(indices) / cols))

    fig, axes = plt.subplots(
        rows,
        cols,
        figsize=(12, 4 * rows)
    )

    axes = np.array(axes).reshape(-1)

    for i, index in enumerate(indices):
        axes[i].imshow(volume[index], cmap=cmap)
        axes[i].set_title(f"Slice {index}")
        axes[i].axis("off")

    for i in range(len(indices), len(axes)):
        axes[i].axis("off")

    plt.tight_layout()
    plt.show()


def display_slice_grid(
    slices,
    num_slices=9,
    cmap="gray"
):
    """
    Display a grid of extracted 2D slices.
    """

    if len(slices) == 0:
        raise ValueError("No slices available to display.")

    indices = np.linspace(
        0,
        len(slices) - 1,
        min(num_slices, len(slices)),
        dtype=int
    )

    cols = 3
    rows = int(np.ceil(len(indices) / cols))

    fig, axes = plt.subplots(
        rows,
        cols,
        figsize=(12, 4 * rows)
    )

    axes = np.array(axes).reshape(-1)

    for i, index in enumerate(indices):
        axes[i].imshow(slices[index], cmap=cmap)
        axes[i].set_title(f"Extracted Slice {index}")
        axes[i].axis("off")

    for i in range(len(indices), len(axes)):
        axes[i].axis("off")

    plt.tight_layout()
    plt.show()
