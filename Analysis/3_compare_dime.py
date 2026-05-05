import numpy as np
import matplotlib.pyplot as plt

models = {
    "dim=9": "dimen_9/learning-curve.out",
    "dim=18": "dimen_18/learning-curve.out",
    "dim=42": "dimen_42/learning-curve.out",
    "dim=54": "model3/learning-curve.out",
}

plt.figure(figsize=(6,5))

for label, path in models.items():
    epochs = []
    rmse_train = []
    rmse_test = []

    with open(path, 'r') as f:
        for line in f:
            if line.startswith('#') or len(line.strip()) == 0:
                continue
            
            parts = line.split()
            
            epochs.append(int(parts[0]))
            rmse_train.append(float(parts[1]))  # RMSEpa_Etrain_pu
            rmse_test.append(float(parts[2]))   # RMSEpa_Etest_pu

    epochs = np.array(epochs)
    rmse_train = np.array(rmse_train)
    rmse_test = np.array(rmse_test)


    plt.plot(epochs, rmse_test, label=f"{label} (test)")
    # plt.plot(epochs, rmse_train, '--', label=f"{label} (train)")

plt.xlabel("Epoch")
plt.ylabel("Energy RMSE per atom")
plt.yscale("log")   # 
plt.legend()
plt.tight_layout()

plt.savefig("rmse_compare.png", dpi=300)
plt.show()
