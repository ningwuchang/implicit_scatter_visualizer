# src/visualization.py
# Visualization functions using PyVista
import pyvista as pv
import numpy as np

def show_mesh(verts, faces, color="lightblue", opacity=1.0, show_edges=False, add_axes=True):
    """
    Show a single mesh (verts, faces) interactively using PyVista
    """
    # Convert faces to PyVista format: n_vertices + indices per face
    faces_pv = np.hstack([np.full((faces.shape[0], 1), 3), faces]).flatten()
    mesh = pv.PolyData(verts, faces_pv)
    
    p = pv.Plotter()
    p.add_mesh(mesh, color=color, opacity=opacity, show_edges=show_edges)
    
    if add_axes:
        p.add_axes()
    
    p.show()
    return mesh

def show_multiple_meshes(mesh_list, color_list=None, opacity_list=None, show_edges=False):
    """
    Show multiple meshes with different colors and opacities
    mesh_list: list of (verts, faces) tuples
    color_list: list of colors
    opacity_list: list of opacities
    """
    p = pv.Plotter()
    for i, (verts, faces) in enumerate(mesh_list):
        faces_pv = np.hstack([np.full((faces.shape[0], 1), 3), faces]).flatten()
        mesh = pv.PolyData(verts, faces_pv)
        
        color = color_list[i] if color_list is not None else "lightblue"
        opacity = opacity_list[i] if opacity_list is not None else 1.0
        
        p.add_mesh(mesh, color=color, opacity=opacity, show_edges=show_edges)
    
    p.add_axes()
    p.show()

def load_stl_and_show(filename, color="lightblue", opacity=1.0, show_edges=False):
    """
    Load STL file and show interactively
    """
    mesh = pv.read(filename)
    p = pv.Plotter()
    p.add_mesh(mesh, color=color, opacity=opacity, show_edges=show_edges)
    p.add_axes()
    p.show()
    return mesh

