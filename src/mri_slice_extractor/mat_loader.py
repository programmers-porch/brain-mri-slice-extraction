
from scipy.io import loadmat


def load_mat_volume(mat_path, variable_name):
    """
    Load a 3D MRI volume from a MATLAB .mat file.
    """

    mat_data = loadmat(mat_path)

    if variable_name not in mat_data:
        available = [
            key for key in mat_data
            if not key.startswith("__")
        ]

        raise KeyError(
            f"Variable '{variable_name}' not found. "
            f"Available variables: {available}"
        )

    volume = mat_data[variable_name]

    return volume
