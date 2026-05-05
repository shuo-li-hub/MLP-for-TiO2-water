import numpy as np
import matplotlib.pyplot as plt

fx_list, fy_list, fz_list = [], [], []

with open("input.data", "r") as f:
    for line in f:
        parts = line.strip().split()
        if len(parts) == 0:
            continue
        
        if parts[0] == "atom":
            fx = float(parts[-3])
            fy = float(parts[-2])
            fz = float(parts[-1])
            
            fx_list.append(fx)
            fy_list.append(fy)
            fz_list.append(fz)

fx = np.array(fx_list)
fy = np.array(fy_list)
fz = np.array(fz_list)

fmag = np.sqrt(fx**2 + fy**2 + fz**2)

print("Number of atomic force samples:", len(fx))
print("Fx mean/std:", fx.mean(), fx.std())
print("Fy mean/std:", fy.mean(), fy.std())
print("Fz mean/std:", fz.mean(), fz.std())
print("|F| mean/std:", fmag.mean(), fmag.std())

plt.figure(figsize=(6,4))
plt.hist(fx, bins=50, alpha=0.6, label="Fx")
plt.hist(fy, bins=50, alpha=0.6, label="Fy")
plt.hist(fz, bins=50, alpha=0.6, label="Fz")
plt.xlabel("Force component")
plt.ylabel("Count")
plt.title("Force component distribution")
plt.legend()
plt.tight_layout()
plt.savefig('Force_1.png')
plt.show()

plt.figure(figsize=(6,4))
plt.hist(fmag, bins=50)
plt.xlabel("|F| (eV/Å)")
plt.ylabel("Count")
plt.title("Force magnitude distribution")
plt.tight_layout()
plt.savefig('Force_2.png')
plt.show()