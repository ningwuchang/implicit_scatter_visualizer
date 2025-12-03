# src/io.py
# Export functions for STL/PLY/OBJ and saving npz
import numpy as np

def write_ascii_stl(filename, verts, faces, solid_name="mesh"):
    """
    Write STL file in ASCII format from verts/faces
    """
    with open(filename, 'w') as f:
        f.write(f"solid {solid_name}\n")
        for face in faces:
            v0, v1, v2 = verts[face]
            normal = np.cross(v1 - v0, v2 - v0)
            norm = np.linalg.norm(normal)
            if norm == 0:
                normal = np.array([0.0,0.0,0.0])
            else:
                normal = normal / norm
            f.write(f"  facet normal {normal[0]:.6e} {normal[1]:.6e} {normal[2]:.6e}\n")
            f.write("    outer loop\n")
            for v in [v0, v1, v2]:
                f.write(f"      vertex {v[0]:.6e} {v[1]:.6e} {v[2]:.6e}\n")
            f.write("    endloop\n")
            f.write("  endfacet\n")
        f.write(f"endsolid {solid_name}\n")

def save_npz(filename, **kwargs):
    """
    Save numpy arrays in compressed format
    """
    np.savez_compressed(filename, **kwargs)
