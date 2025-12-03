#!/usr/bin/env python3
# # scripts/run_minimal.py
# Minimal example runner
import numpy as np
from src import sampling, implicit_functions, mesh_reconstruction, io, visualization as vis

# 1️⃣ 生成网格
X, Y, Z, dx = sampling.uniform_grid(N=64)

# 2️⃣ 计算三相 TPPS 隐函数
values = implicit_functions.implicit_function(X, Y, Z)

# 3️⃣ 网格重建
verts, faces = mesh_reconstruction.marching_cubes_grid(values, dx=dx, level=0.0)

# 4️⃣ 输出 STL
io.write_ascii_stl("tpps_minimal.stl", verts, faces, solid_name="tpps_minimal")
print("STL 文件生成完成: tpps_minimal.stl")

# 5️⃣ 可交互可视化
vis.show_mesh(verts, faces, color="lightblue", opacity=1.0, show_edges=False)
