# src/mesh_reconstruction.py
# marching_cubes / point cloud reconstruction functions
import numpy as np
from skimage import measure

def marching_cubes_grid(values, dx=1.0, level=0.0):
    """
    values: 3D numpy array
    dx: spacing
    level: iso-value for surface
    Returns verts, faces
    """
    verts, faces, normals, values_out = measure.marching_cubes(values.astype(np.float32), level=level, spacing=(dx,dx,dx))
    return verts, faces
