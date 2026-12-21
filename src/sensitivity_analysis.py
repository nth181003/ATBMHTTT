
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# 1. Doc du lieu USD
project_dir = Path(__file__).resolve().parent.parent
file_path = project_dir / "data" / "loss_usd.csv"

df = pd.read_csv(file_path)

losses = pd.to_numeric(
    df["impact.overall_amount"],
    errors="coerce"
).dropna().to_numpy()

losses = losses[losses > 0]

# 2. Tao hai bo du lieu
p95 = np.percentile(losses, 95)

original_losses = losses
capped_losses = np.minimum(losses, p95)

print("===== THONG TIN NGOAI LE =====")
print("So ban ghi:", len(losses))
print("Gia tri P95 (USD):", p95)
print("Gia tri lon nhat goc:", np.max(losses))
print("Gia tri lon nhat sau gioi han:", np.max(capped_losses))

# 3. Ham mo phong hai phuong an
def simulate(loss_data, probability, seed=42, n=10000):
    rng = np.random.default_rng(seed)

    investment_cost = 150000
    effectiveness = 0.7
    discount_rate = 0.08

    monthly_probability = 1 - (1 - probability) ** (1 / 12)

    now_costs = np.zeros(n)
    delay_costs = np.zeros(n)

    for i in range(n):
        now_total = investment_cost
        delay_total = 0

        for month in range(24):
            discount = (1 + discount_rate) ** (-month / 12)

            if rng.random() < monthly_probability:
                loss = rng.choice(loss_data)

                now_total += loss * (1 - effectiveness) * discount

                if month < 12:
                    delay_total += loss * discount
                else:
                    delay_total += (
                        loss * (1 - effectiveness) * discount
                    )

            if month == 12:
                delay_total += investment_cost * discount

        now_costs[i] = now_total
        delay_costs[i] = delay_total

    return np.mean(now_costs), np.mean(delay_costs)


# 4. Chay so sanh
probabilities = [0.005, 0.03, 0.25]
seeds = [11, 22, 33]

results = []

for probability in probabilities:
    for seed in seeds:
        for name, loss_data in [
            ("Original", original_losses),
            ("Capped_P95", capped_losses)
        ]:
            now, delay = simulate(
                loss_data, probability, seed
            )

            results.append({
                "Probability": probability,
                "Seed": seed,
                "Dataset": name,
                "Deploy_Now": now,
                "Delay": delay,
                "Difference_Delay_Minus_Now": delay - now
            })

results_df = pd.DataFrame(results)

# 5. Luu ket qua
output_dir = project_dir / "outputs"
output_dir.mkdir(exist_ok=True)

results_df.to_csv(
    output_dir / "sensitivity_results.csv",
    index=False,
    encoding="utf-8-sig"
)

summary = results_df.groupby(
    ["Probability", "Dataset"]
)[["Deploy_Now", "Delay", "Difference_Delay_Minus_Now"]].mean()

print("\n===== KET QUA PHAN TICH DO NHAY =====")
print(summary.to_string())

# 6. Ve bieu do
fig, axes = plt.subplots(1, 2, figsize=(13, 5))

for ax, dataset_name in zip(
    axes, ["Original", "Capped_P95"]
):
    subset = results_df[
        results_df["Dataset"] == dataset_name
    ]

    chart_data = subset.groupby(
        "Probability"
    )[["Deploy_Now", "Delay"]].mean()

    chart_data.plot(
        kind="bar",
        ax=ax,
        title=dataset_name
    )

    ax.set_xlabel("Annual Attack Probability")
    ax.set_ylabel("Expected Cost (USD)")
    ax.tick_params(axis="x", rotation=0)

plt.suptitle("Sensitivity Analysis: Original vs Capped P95")
plt.tight_layout()

plt.savefig(
    output_dir / "sensitivity_comparison.png",
    dpi=200
)

plt.show()

print("\nDA HOAN THANH PHAN TICH DO NHAY!")
