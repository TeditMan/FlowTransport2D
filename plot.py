import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path

project_dir = Path(__file__).resolve().parent
results_dir = project_dir / "out" / "build" / "x64-debug" / "results"


resolutions = [25, 50, 100, 200]

plt.figure(figsize=(12, 7))

for nx in resolutions:
    data = pd.read_csv(results_dir / f"Nx_{nx}" / "comparison.csv")

    plt.plot(
        data["Time"],
        data["Numerical"],
        label=f"Nx = {nx}",
        linewidth=1.5
    )

plt.plot(
    data["Time"],
    data["Analytical"],
    "k--",
    label="Analytical solution",
    linewidth=2
)

plt.xlabel("Time, days")
plt.ylabel("Concentration")
plt.title("Numerical and analytical solutions")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig("comparison.png", dpi=300)
plt.show()