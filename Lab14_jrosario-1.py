"""
Joel Rosario
Heart Formula Graph
This programs graphs (x^2 + y^2 -1)^3 - x^2 *y^3
8/82025
"""

import numpy as np 
import matplotlib.pyplot as plt

def plot_implicit_heart(n=800, xlim=(-1.5, 1.5), ylim=(-1.5, 1.5)):
    x = np.linspace(*xlim, n)
    y = np.linspace(*ylim, n)
    X, Y = np.meshgrid(x, y)
    plt.style.use('dark_background')
    F = (X**2 + Y**2 - 1)**3 - (X**2) * (Y**3)

    plt.figure(figsize=(6, 6))
    plt.contour(X, Y, F, levels=[0], colors='red', linewidths=3)
    plt.gca().set_aspect('equal', adjustable='box')
    plt.title("Heart Formula", fontsize=25)
    plt.grid(True)
    plt.xticks([])
    plt.yticks([])
    plt.show()


plot_implicit_heart()