# Tests for visualization

import sys
import os

# 假设 tests/ 与 src/ 在同一目录下
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src import visualization as vis
from src import sampling, implicit_functions, mesh_reconstruction

# 生成一个最小网格
X,Y,Z,dx = sampling.uniform_grid(N=64)
values = implicit_functions.implicit_function(X,Y,Z)

# 生成网格
verts, faces = mesh_reconstruction.marching_cubes_grid(values, dx=dx, level=0.0)

# 可交互显示
vis.show_mesh(verts, faces, color="lightgreen", opacity=0.8, show_edges=True)



