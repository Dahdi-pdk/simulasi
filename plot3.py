import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# Molekul contoh (segitiga sama sisi, seperti NH3 dilihat dari atas)
points = np.array([[0,0],[1,0],[0.5,np.sqrt(3)/2]])

# Setup figure dengan 5 subplot (E, Cn, σ, i, Sn)
fig, axes = plt.subplots(1,5, figsize=(15,3))
titles = ["Identitas (E)", "Rotasi (C₃)", "Refleksi (σv)", "Inversi (i)", "Rotasi-Refleksi (S₄)"]
plots = []

for ax, title in zip(axes, titles):
    ax.set_xlim(-2,2)
    ax.set_ylim(-2,2)
    ax.set_aspect('equal')
    ax.set_title(title, fontsize=10)
    ax.axis('off')
    scatter = ax.scatter(points[:,0], points[:,1], color='blue', s=80)
    plots.append(scatter)
    
    # Tambahkan garis elemen simetri sesuai dengan operasi
    if title == "Rotasi (C₃)":
        # Sumbu rotasi C₃ (vertikal melalui pusat)
        ax.plot([0,0], [0,1.5], '--r', label="Sumbu C₃")
        ax.legend(loc="lower right", fontsize=8)
    elif title == "Refleksi (σv)":
        # Bidang cermin σv (vertikal)
        ax.axvline(0, color='g', linestyle='--', label="Bidang σv")
        ax.legend(loc="lower right", fontsize=8)
    elif title == "Inversi (i)":
        # Pusat inversi
        ax.scatter(0, 0, color='black', marker='x', s=80, label="Pusat inversi")
        ax.legend(loc="lower right", fontsize=8)
    elif title == "Rotasi-Refleksi (S₄)":
        # Bidang refleksi horizontal untuk S₄
        ax.axhline(0, color='purple', linestyle='--', label="Bidang σh")
        ax.legend(loc="lower right", fontsize=8)

# Update animasi
def update(frame):
    t = frame/50
    updated_positions = []

    # E: identitas (tetap sama)
    updated_positions.append(points)

    # C3: rotasi 120° (perlahan)
    theta = 2*np.pi/3 * np.sin(t)
    rot_matrix = np.array([[np.cos(theta), -np.sin(theta)],
                           [np.sin(theta), np.cos(theta)]])
    updated_positions.append(points.dot(rot_matrix.T))

    # σv: refleksi terhadap sumbu y (perlahan campur asli dan refleksi)
    reflect_matrix = np.array([[-1,0],[0,1]])
    alpha = (np.sin(t)+1)/2
    reflected = points.dot(reflect_matrix.T)
    mixed = (1-alpha)*points + alpha*reflected
    updated_positions.append(mixed)

    # i: inversi pusat (0,0)
    inverted = -points
    alpha = (np.sin(t)+1)/2
    mixed_i = (1-alpha)*points + alpha*inverted
    updated_positions.append(mixed_i)

    # S4: rotasi 90° lalu refleksi horizontal
    theta_s4 = np.pi/2 * np.sin(t)
    rot_matrix_s4 = np.array([[np.cos(theta_s4), -np.sin(theta_s4)],
                              [np.sin(theta_s4), np.cos(theta_s4)]])
    rotated = points.dot(rot_matrix_s4.T)
    reflect_matrix_s4 = np.array([[1,0],[0,-1]])
    reflected_s4 = rotated.dot(reflect_matrix_s4.T)
    updated_positions.append(reflected_s4)

    # Update scatter plot di masing-masing subplot
    for scatter, pts in zip(plots, updated_positions):
        scatter.set_offsets(pts)
    return plots

ani = animation.FuncAnimation(fig, update, frames=200, interval=50, blit=False)
plt.tight_layout()
plt.show()