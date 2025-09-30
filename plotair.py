import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# ============ Bagian 1: Vibrasi H2O ============
bond_length = 1.0  # O-H bond length (arbitrary unit)
angle_HOH = 104.5 * np.pi/180  # radian

# koordinat atom
O = np.array([0,0])
H1 = np.array([bond_length*np.sin(angle_HOH/2), bond_length*np.cos(angle_HOH/2)])
H2 = np.array([-bond_length*np.sin(angle_HOH/2), bond_length*np.cos(angle_HOH/2)])

# ============ Bagian 2: Operasi Simetri ============
points = np.array([[0,0],[1,0],[0.5,np.sqrt(3)/2]])

# Setup figure besar: 2 baris
fig, axes = plt.subplots(2,5, figsize=(18,7))
titles_top = ["Symmetric Stretching", "Asymmetric Stretching", "Bending"]
titles_bottom = ["Identitas (E)", "Rotasi (C3)", "Refleksi (σv)", "Inversi (i)", "Rotasi-Refleksi (S4)"]
plots = []
lines_vib = []

# Atur subplot vibrasi H2O
for i, title in enumerate(titles_top):
    ax = axes[0,i]
    ax.set_xlim(-2,2)
    ax.set_ylim(-1,2)
    ax.set_aspect('equal')
    ax.set_title(title)
    line, = ax.plot([], [], 'k-', lw=2)
    scatter = ax.scatter([], [], s=200)
    plots.append(scatter)
    lines_vib.append(line)
    ax.legend(["O–H bond"], loc="lower right")
    ax.axis('off')

# sisanya kosong di baris atas
for j in range(3,5):
    axes[0,j].axis('off')

# Atur subplot operasi simetri
for i, title in enumerate(titles_bottom):
    ax = axes[1,i]
    ax.set_xlim(-2,2)
    ax.set_ylim(-2,2)
    ax.set_aspect('equal')
    ax.set_title(title, fontsize=10)
    scatter = ax.scatter(points[:,0], points[:,1], color='blue', s=80)
    plots.append(scatter)
    if title == "Rotasi (C3)":
        ax.plot([0,0],[0,1.5],'--r',label="Sumbu C3")
    elif title == "Refleksi (σv)":
        ax.axvline(0, color='g', linestyle='--',label="Bidang cermin σv")
    elif title == "Inversi (i)":
        ax.scatter(0,0,color='black',marker='x',s=80,label="Pusat inversi")
    elif title == "Rotasi-Refleksi (S4)":
        ax.axhline(0,color='purple',linestyle='--',label="Bidang refleksi σh")
    ax.legend(loc="lower right", fontsize=8)
    ax.axis('off')

# Update animasi
def update(frame):
    t = np.sin(frame/10)
    # Vibrasi H2O
    # 1. symmetric stretching
    scale1 = 1 + 0.2*t
    H1_sym = O + (H1-O)*scale1
    H2_sym = O + (H2-O)*scale1
    lines_vib[0].set_data([O[0],H1_sym[0],O[0],H2_sym[0]], [O[1],H1_sym[1],O[1],H2_sym[1]])
    plots[0].set_offsets([O,H1_sym,H2_sym])

    # 2. asymmetric stretching
    scale2a = 1 + 0.2*t
    scale2b = 1 - 0.2*t
    H1_asym = O + (H1-O)*scale2a
    H2_asym = O + (H2-O)*scale2b
    lines_vib[1].set_data([O[0],H1_asym[0],O[0],H2_asym[0]], [O[1],H1_asym[1],O[1],H2_asym[1]])
    plots[1].set_offsets([O,H1_asym,H2_asym])

    # 3. bending
    delta_angle = 10*np.pi/180 * t
    H1_bend = np.array([bond_length*np.sin(angle_HOH/2+delta_angle),
                        bond_length*np.cos(angle_HOH/2+delta_angle)])
    H2_bend = np.array([-bond_length*np.sin(angle_HOH/2+delta_angle),
                        bond_length*np.cos(angle_HOH/2+delta_angle)])
    lines_vib[2].set_data([O[0],H1_bend[0],O[0],H2_bend[0]], [O[1],H1_bend[1],O[1],H2_bend[1]])
    plots[2].set_offsets([O,H1_bend,H2_bend])

    # Operasi simetri
    t2 = frame/50
    updated_positions = []

    # E
    updated_positions.append(points)

    # C3
    theta = 2*np.pi/3 * np.sin(t2)
    rot_matrix = np.array([[np.cos(theta), -np.sin(theta)],
                           [np.sin(theta), np.cos(theta)]])
    updated_positions.append(points.dot(rot_matrix.T))

    # σv
    reflect_matrix = np.array([[-1,0],[0,1]])
    alpha = (np.sin(t2)+1)/2
    reflected = points.dot(reflect_matrix.T)
    mixed = (1-alpha)*points + alpha*reflected
    updated_positions.append(mixed)

    # i
    inverted = -points
    alpha = (np.sin(t2)+1)/2
    mixed_i = (1-alpha)*points + alpha*inverted
    updated_positions.append(mixed_i)

    # S4
    theta_s4 = np.pi/2 * np.sin(t2)
    rot_matrix_s4 = np.array([[np.cos(theta_s4), -np.sin(theta_s4)],
                              [np.sin(theta_s4), np.cos(theta_s4)]])
    rotated = points.dot(rot_matrix_s4.T)
    reflect_matrix_s4 = np.array([[1,0],[0,-1]])
    reflected_s4 = rotated.dot(reflect_matrix_s4.T)
    updated_positions.append(reflected_s4)

    # Update subplot operasi simetri
    for i, pts in enumerate(updated_positions):
        plots[i+3].set_offsets(pts)

    return plots + lines_vib

ani = animation.FuncAnimation(fig, update, frames=200, interval=50, blit=False)
plt.show()
