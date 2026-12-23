import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path

project_dir = Path(__file__).resolve().parent
matches = list(project_dir.rglob("results/Nx_25/comparison.csv"))

if not matches:
    raise FileNotFoundError("Run the C++ simulation first.")

results_dir = max(matches, key=lambda p: p.stat().st_mtime).parent.parent

print("Results directory:", results_dir)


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



plt.figure(figsize=(12, 7))

for nx in resolutions:
    data = pd.read_csv(results_dir / f"Nx_{nx}" / "comparison.csv")

    plt.plot(
        data["Time"],
        data["Absolute_error"],
        label=f"Nx = {nx}",
        linewidth=1.5
    )

plt.axvline(
    x=1.0,
    color="black",
    linestyle="--",
    label="Analytical arrival time"
)

plt.xlabel("Time, days")
plt.ylabel("Absolute error")
plt.title("Absolute error of the numerical solution")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig("absolute_error.png", dpi=300)











summary = pd.read_csv(results_dir / "summary.csv")

plt.figure(figsize=(10, 7))

plt.loglog(
    summary["Nx"],
    summary["RMSE"],
    "o-",
    label="RMSE",
    linewidth=2
)

plt.loglog(
    summary["Nx"],
    summary["Max_error"],
    "s-",
    label="Maximum absolute error",
    linewidth=2
)

plt.xlabel("Nx")
plt.ylabel("Error")
plt.title("Mesh conv")

plt.xticks(resolutions, labels=resolutions)

plt.legend()
plt.grid(True, which="both", linestyle="--")
plt.tight_layout()

plt.savefig("convergence.png", dpi=300)

plt.show()

