# src/implicit_functions.py
# Define implicit functions (G1, G2, theta, etc.)
import numpy as np


def G1(X, Y, Z):
    """Compute G1 function."""
    return (np.cos(2*np.pi*X) + np.cos(2*np.pi*Y) + np.cos(2*np.pi*Z)
            + 0.5*(np.cos(2*np.pi*(X+Y)) + np.cos(2*np.pi*(Y+Z)) + np.cos(2*np.pi*(Z+X))))

def G2(X, Y, Z):
    """Compute G2 function."""
    return (np.sin(2*np.pi*X) + np.sin(2*np.pi*Y) + np.sin(2*np.pi*Z)
            + 0.5*(np.sin(2*np.pi*(X+Y)) + np.sin(2*np.pi*(Y+Z)) + np.sin(2*np.pi*(Z+X))))

def theta(X, Y, Z):
    """Compute theta = atan2(G2,G1)."""
    return np.arctan2(G2(X,Y,Z), G1(X,Y,Z))

def implicit_function(X, Y, Z):
    """
    Minimal example implicit function: cosine of 3*theta to get 3 phases.
    Return value can be used for marching_cubes.
    """
    return np.cos(3 * theta(X, Y, Z))
