import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("0_water_dielectric.csv", encoding="utf-8-sig")
df["Freq_GHz"] = pd.to_datetime(df["Freq_GHz"])

plt.figure(figsize=(10, 4))
plt.plot(df["Freq_GHz"], df["Eps_Real"], marker="o", label="Eps_Real")
plt.title("CSV Data Graph")
plt.xlabel("Freq_GHz")
plt.ylabel("Eps_Real")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("graph.png", dpi=150)
plt.show()

