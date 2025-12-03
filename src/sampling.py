# src/sampling.py
# Sampling functions: uniform grid / random scatter
import numpy as np

def uniform_grid(N=64, L=1.0):
    """
    Create a uniform grid of size N^3 over [0, L)^3.
    Returns X, Y, Z of shape (N,N,N) and spacing dx
    """
    xs = np.linspace(0, L, N, endpoint=False)
    X, Y, Z = np.meshgrid(xs, xs, xs, indexing='ij')
    dx = L / (N-1)
    return X, Y, Z, dx

def random_scatter(M=10000, L=1.0):
    """
    Generate M random points in [0,L)^3
    """
    pts = np.random.rand(M,3) * L
    return pts

