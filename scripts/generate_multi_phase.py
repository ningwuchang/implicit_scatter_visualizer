# scripts/generate_multi_phase.py
# #!/usr/bin/env python3
# Multi-phase generation runner
import numpy as np
from src import sampling, implicit_functions, mesh_reconstruction, io, visualization as vis

# 1️⃣ 设置网格
X, Y, Z, dx = sampling.uniform_grid(N=64)

# 2️⃣ 计算三相 TPPS 隐函数
values = implicit_functions.implicit_function(X, Y, Z)

# 3️⃣ 为每一相生成网格
mesh_list = []
colors = ["red", "green", "blue"]
opacities = [0.5, 0.5, 0.5]

for phase_idx in range(3):
    # 对每相提取 iso-value
    iso_value = np.cos(2 * np.pi * phase_idx / 3)
    verts, faces = mesh_reconstruction.marching_cubes_grid(values, dx=dx, level=iso_value)
    mesh_list.append((verts, faces))
    
    # 输出 STL
    io.write_ascii_stl(f"tpps_phase_{phase_idx}.stl", verts, faces, solid_name=f"phase_{phase_idx}")

print("多相 STL 文件生成完成: tpps_phase_0.stl, tpps_phase_1.stl, tpps_phase_2.stl")

# 4️⃣ 可交互显示
vis.show_multiple_meshes(mesh_list, color_list=colors, opacity_list=opacities, show_edges=True)
