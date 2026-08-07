import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

#THE STANDARD OBJECT: unit cube, one corner at the origin
CUBE = np.array([
    [0, 0, 0], [1, 0, 0], [1, 1, 0], [0, 1, 0],   # 0-3: bottom
    [0, 0, 1], [1, 0, 1], [1, 1, 1], [0, 1, 1],   # 4-7: top
], dtype=float)

FACES = {
    "bottom": [0, 1, 2, 3],
    "top":    [4, 5, 6, 7],
    "front":  [0, 1, 5, 4],   # y = 0
    "back":   [3, 2, 6, 7],   # y = 1
    "left":   [0, 3, 7, 4],   # x = 0
    "right":  [1, 2, 6, 5],   # x = 1
}

NEUTRAL_COLOR = "#E3E3DE"   # every face that does NOT move
MOVED_COLOR   = "#F5A623"   # the one face that slides (same color for all 3 demos)
THEME = {"x": "#D62728", "y": "#2CA02C", "z": "#1F77B4"}  # fixed-face outline, per shear

#THE THREE SHEAR MATRICES (one factor each : one face stays fixed)
def shear_x(s):
    """x displaced by y. Fixed face: front (y=0). Moving face: back (y=1)."""
    return np.array([[1, s, 0], [0, 1, 0], [0, 0, 1]])
 
def shear_y(s):
    """y displaced by z. Fixed face: bottom (z=0). Moving face: top (z=1)."""
    return np.array([[1, 0, 0], [0, 1, s], [0, 0, 1]])
 
def shear_z(s):
    """z displaced by x. Fixed face: left (x=0). Moving face: right (x=1)."""
    return np.array([[1, 0, 0], [0, 1, 0], [s, 0, 1]])
 
FACTOR = 1.0  # shear amount used in every figure below
 
TRANSFORMS = {
    "Shear along X-axis": dict(matrix=shear_x(FACTOR), fixed="front", moved="back",  theme="x",
                                note="front face fixed, back face slides in +X"),
    "Shear along Y-axis": dict(matrix=shear_y(FACTOR), fixed="bottom", moved="top",   theme="y",
                                note="bottom face fixed, top face slides in +Y"),
    "Shear along Z-axis": dict(matrix=shear_z(FACTOR), fixed="left", moved="right",   theme="z",
                                note="left face fixed, right face slides in +Z"),
}

#TRANSFORM + PLOT

def apply_transform(matrix, points=CUBE):
    return points @ matrix.T
 
 
def plot_cube(ax, verts, moved=None, fixed=None, theme=None, title=""):
    face_list, colors = [], []
    for name, idx in FACES.items():
        face_list.append(verts[idx])
        colors.append(MOVED_COLOR if name == moved else NEUTRAL_COLOR)
 
    ax.add_collection3d(Poly3DCollection(
        face_list, facecolors=colors, edgecolors="black", linewidths=1.1, alpha=0.9
    ))
 
    if fixed is not None:
        loop = FACES[fixed] + [FACES[fixed][0]]
        pts = verts[loop]
        ax.plot(pts[:, 0], pts[:, 1], pts[:, 2], color=THEME[theme], linewidth=3.2, zorder=15)
 
    ax.scatter(verts[:, 0], verts[:, 1], verts[:, 2], color="black", s=14, zorder=16)
 
    lim = 2.2
    ax.set_xlim(-0.3, lim); ax.set_ylim(-0.3, lim); ax.set_zlim(-0.3, lim)
    ax.set_xlabel("X"); ax.set_ylabel("Y"); ax.set_zlabel("Z")
    ax.set_title(title, fontsize=11, fontweight="bold")
    ax.set_box_aspect([1, 1, 1])
    ax.view_init(elev=20, azim=35)
 
 
def matrix_str(M):
    return "\n".join("[" + "  ".join(f"{v:5.2f}" for v in row) + "]" for row in M)

#GENERATE FIGURES
def save_original():
    fig = plt.figure(figsize=(6, 6))
    ax = fig.add_subplot(111, projection="3d")
    plot_cube(ax, CUBE, title="Original Cube")
    fig.tight_layout()
    fig.savefig("original_cube.png", dpi=200)
    plt.close(fig)
 
 
def save_individual():
    for name, info in TRANSFORMS.items():
        verts = apply_transform(info["matrix"])
        fig = plt.figure(figsize=(6, 6))
        ax = fig.add_subplot(111, projection="3d")
        plot_cube(ax, verts, moved=info["moved"], fixed=info["fixed"], theme=info["theme"],
                  title=f"{name}\n({info['note']})")
        fig.tight_layout()
        fig.subplots_adjust(bottom=0.08)
        fig.text(0.5, 0.015, "orange = face that moved   |   colored outline = fixed face",
                  ha="center", fontsize=9, color="#555555")
        fname = name.lower().replace(" ", "_").replace("-", "_") + ".png"
        fig.savefig(fname, dpi=200)
        plt.close(fig)
        print(f"Saved {fname}\n{matrix_str(info['matrix'])}\n")
 
 
def save_comparison():
    fig = plt.figure(figsize=(12, 10))
    ax1 = fig.add_subplot(221, projection="3d")
    plot_cube(ax1, CUBE, title="Original Cube")
 
    for i, (name, info) in enumerate(TRANSFORMS.items(), start=2):
        ax = fig.add_subplot(2, 2, i, projection="3d")
        verts = apply_transform(info["matrix"])
        plot_cube(ax, verts, moved=info["moved"], fixed=info["fixed"], theme=info["theme"], title=name)
 
    fig.suptitle("Original Cube vs. Shear Transformations", fontsize=14, fontweight="bold")
    fig.tight_layout()
    fig.subplots_adjust(bottom=0.06)
    fig.text(0.5, 0.01, "orange = face that moved   |   colored outline = fixed face",
              ha="center", fontsize=10, color="#555555")
    fig.savefig("comparison_grid.png", dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    save_original()
    save_individual()
    save_comparison()
    print("Done.")