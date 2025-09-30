import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib.animation import FuncAnimation

# -------------------------
# Definisi koordinat molekul (H2O)
# O di pusat, H di sisi
atoms = ['O', 'H', 'H']
coords = np.array([
    [0.0, 0.0, 0.0],       # O
    [0.9572, 0.0, 0.0],    # H1
    [-0.2390, 0.9270, 0.0] # H2
])

# Warna atom
colors = {'O':'red', 'H':'white'}
sizes = {'O':300, 'H':150}

# -------------------------
# Fungsi transformasi
def rotate(coords, axis='z', angle_deg=0):
    angle = np.radians(angle_deg)
    if axis == 'x':
        R = np.array([[1,0,0],
                      [0,np.cos(angle), -np.sin(angle)],
                      [0,np.sin(angle), np.cos(angle)]])
    elif axis == 'y':
        R = np.array([[np.cos(angle),0,np.sin(angle)],
                      [0,1,0],
                      [-np.sin(angle),0,np.cos(angle)]])
    elif axis == 'z':
        R = np.array([[np.cos(angle), -np.sin(angle),0],
                      [np.sin(angle), np.cos(angle),0],
                      [0,0,1]])
    return coords @ R.T

def reflect(coords, plane='xy'):
    if plane == 'xy':
        R = np.diag([1,1,-1])
    elif plane == 'yz':
        R = np.diag([-1,1,1])
    elif plane == 'xz':
        R = np.diag([1,-1,1])
    return coords @ R.T

def invert(coords):
    return -coords

# -------------------------
# Setup plot
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.set_xlim(-2,2)
ax.set_ylim(-2,2)
ax.set_zlim(-2,2)
ax.set_box_aspect([1,1,1])
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
ax.set_title('Simulasi Operasi Simetri Molekul H2O')

# Plot awal
scatters = []
for i, atom in enumerate(atoms):
    scat = ax.scatter(*coords[i], color=colors[atom], s=sizes[atom], label=atom)
    scatters.append(scat)
ax.legend()

# -------------------------
# Fungsi animasi
n_frames = 100
operation = 'rotate'  # 'rotate', 'reflect', 'invert'

def animate(frame):
    angle = frame * 360 / n_frames  # rotasi 360 derajat
    if operation == 'rotate':
        new_coords = rotate(coords, axis='z', angle_deg=angle)
    elif operation == 'reflect':
        new_coords = reflect(coords, plane='xz')
    elif operation == 'invert':
        t = frame / n_frames
        new_coords = coords * (1-2*t)  # linear interpolation
    for i, scat in enumerate(scatters):
        scat._offsets3d = (new_coords[i,0], new_coords[i,1], new_coords[i,2])
    return scatters

anim = FuncAnimation(fig, animate, frames=n_frames, interval=50, blit=False, repeat=True)

plt.show()
