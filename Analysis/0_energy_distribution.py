import numpy as np
from ase import Atoms

def read_n2p2_inputdata(filename):
    frames = []
    with open(filename, "r") as f:
        lines = f.readlines()

    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if line == "begin":
            cell = []
            symbols = []
            positions = []
            energy = None

            i += 1
            while i < len(lines):
                line = lines[i].strip()
                if line.startswith("comment"):
                    if "E =" in line:
                        try:
                            energy = float(line.split("E =")[-1].strip())
                        except ValueError:
                            pass
                elif line.startswith("lattice"):
                    parts = line.split()
                    cell.append([float(parts[1]), float(parts[2]), float(parts[3])])
                elif line.startswith("atom"):
                    parts = line.split()
                    x, y, z = map(float, parts[1:4])
                    symbol = parts[4]
                    positions.append([x, y, z])
                    symbols.append(symbol)
                elif line == "end":
                    atoms = Atoms(symbols=symbols, positions=positions, cell=cell, pbc=True)
                    atoms.info["energy"] = energy
                    frames.append(atoms)
                    break
                i += 1
        i += 1
    return frames

import matplotlib.pyplot as plt

frames = read_n2p2_inputdata("input.data")

print("Number of frames:", len(frames))
print("Atoms per frame:", len(frames[0]))
print("Chemical symbols:", set(frames[0].get_chemical_symbols()))

energies = [a.info.get("energy") for a in frames if a.info.get("energy") is not None]

plt.hist(energies, bins=50)
plt.xlabel("Energy (eV)")
plt.ylabel("Count")
plt.title("Energy distribution")
plt.savefig('Energy.png')
plt.show()

