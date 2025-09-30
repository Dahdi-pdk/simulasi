import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# Parameter molekul H2O
bond_length = 1.0  # O-H bond length (arbitrary unit)
angle_HOH = 104.5 * np.pi/180  # in radians

# Koordinat atom awal
O = np.array([0,0])
H1 = np.array([bond_length*np.sin(angle_HOH/2), bond_length*np.cos(angle_HOH/2)])
H2 = np.array([-bond_length*np.sin(angle_HOH/2), bond_length*np.cos(angle_HOH/2)])

# Setup figure
fig, axes = plt.subplots(1,3, figsize=(12,4))
titles = ["Symmetric Stretching", "Asymmetric Stretching", "Bending"]
lines, scatters = [], []

for ax, title in zip(axes, titles):
    ax.set_xlim(-2,2)
    ax.set_ylim(-1,2)
    ax.set_aspect('equal')
    ax.set_title(title)
    line, = ax.plot([], [], 'k-', lw=2)
    scatter = ax.scatter([], [], s=200)
    lines.append(line)
    scatters.append(scatter)
    ax.axis('off')

# Animasi update
def update(frame):
    t = np.sin(frame/10)
    frames = []

    # Mode 1: symmetric stretching
    scale1 = 1 + 0.2*t
    H1_sym = O + (H1-O)*scale1
    H2_sym = O + (H2-O)*scale1
    lines[0].set_data([O[0],H1_sym[0],O[0],H2_sym[0]], [O[1],H1_sym[1],O[1],H2_sym[1]])
    scatters[0].set_offsets([O,H1_sym,H2_sym])

    # Mode 2: asymmetric stretching
    scale2a = 1 + 0.2*t
    scale2b = 1 - 0.2*t
    H1_asym = O + (H1-O)*scale2a
    H2_asym = O + (H2-O)*scale2b
    lines[1].set_data([O[0],H1_asym[0],O[0],H2_asym[0]], [O[1],H1_asym[1],O[1],H2_asym[1]])
    scatters[1].set_offsets([O,H1_asym,H2_asym])

    # Mode 3: bending (ubah sudut)
    delta_angle = 10*np.pi/180 * t  # ±10°
    H1_bend = np.array([bond_length*np.sin(angle_HOH/2+delta_angle),
                        bond_length*np.cos(angle_HOH/2+delta_angle)])
    H2_bend = np.array([-bond_length*np.sin(angle_HOH/2+delta_angle),
                        bond_length*np.cos(angle_HOH/2+delta_angle)])
    lines[2].set_data([O[0],H1_bend[0],O[0],H2_bend[0]], [O[1],H1_bend[1],O[1],H2_bend[1]])
    scatters[2].set_offsets([O,H1_bend,H2_bend])

    return lines + scatters

ani = animation.FuncAnimation(fig, update, frames=200, interval=50, blit=False)
plt.show()
