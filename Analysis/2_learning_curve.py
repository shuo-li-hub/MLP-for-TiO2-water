import numpy as np
import matplotlib.pyplot as plt

data = np.loadtxt("learning-curve.out", comments="#")

epoch = data[:, 0]

# Energy per atom RMSE
E_train = data[:, 1]
E_test  = data[:, 2]

# Force RMSE
F_train = data[:, 9]
F_test  = data[:, 10]

fig, axes = plt.subplots(1, 2, figsize=(10, 4), sharex=True)

axes[0].plot(epoch, E_train, label="Train")
axes[0].plot(epoch, E_test, label="Test")
axes[1].set_xlabel("Epoch")
axes[0].set_yscale("log")
axes[0].set_ylabel("RMSE (eV/atom)")
axes[0].set_title("Per-atom Energy RMSE")
axes[0].legend()

axes[1].plot(epoch, F_train, label="Train")
axes[1].plot(epoch, F_test, label="Test")
axes[1].set_yscale("log")
axes[1].set_xlabel("Epoch")
axes[1].set_ylabel("RMSE (eV/Å)")
axes[1].set_title("Force RMSE")
axes[1].legend()

plt.tight_layout()
plt.savefig("RMSE_combined.png", dpi=300)
plt.show()