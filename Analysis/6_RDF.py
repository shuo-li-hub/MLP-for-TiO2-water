import numpy as np
import matplotlib.pyplot as plt

pairs = ["O-Ti", "H-H", "H-Ti", "Ti-Ti"]

files = {
    "O-Ti": ("aimd_O_Ti.dat", "nnp_O_Ti.dat"),
    "H-H": ("aimd_H_H.dat", "nnp_H_H.dat"),
    "H-Ti": ("aimd_H_Ti.dat", "nnp_H_Ti.dat"),
    "Ti-Ti": ("aimd_Ti_Ti.dat", "nnp_Ti_Ti.dat"),
}

fig, axes = plt.subplots(1, 4, figsize=(14, 3), sharey=False)

for ax, pair in zip(axes, pairs):
    aimd_file, nnp_file = files[pair]

    aimd = np.loadtxt(aimd_file, comments="#")
    nnp = np.loadtxt(nnp_file, comments="#")

    r_aimd = aimd[:, 1]
    g_aimd = aimd[:, 2]

    r_nnp = nnp[:, 1]
    g_nnp = nnp[:, 2]

    ax.plot(r_aimd, g_aimd, label="AIMD", linewidth=2)
    ax.plot(r_nnp, g_nnp, label="NNP MD", linewidth=2, linestyle="--")

    ax.set_title(pair)
    ax.set_xlabel("Distance (Å)")
    ax.grid(alpha=0.3)

axes[0].set_ylabel("g(r)")
axes[0].legend()

plt.suptitle("RDF Comparison between AIMD and NNP MD")
plt.tight_layout()
plt.savefig("rdf_aimd_nnp_comparison.png", dpi=300)
plt.show()