
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
import time

# ==========================================
# 1. DOC DATASET VCDB THAT
# ==========================================

project_dir = Path(__file__).resolve().parent.parent
file_path = project_dir / "data" / "loss_usd.csv"

df = pd.read_csv(file_path)

losses = pd.to_numeric(
    df["impact.overall_amount"],
    errors="coerce"
).dropna()

losses = losses[losses > 0].to_numpy()

print("===== THONG TIN DATASET =====")
print("So ban ghi thiet hai USD:", len(losses))

if len(losses) == 0:
    raise ValueError("Khong co du lieu thiet hai hop le")

# ==========================================
# 2. THIET LAP THAM SO MO PHONG
# ==========================================

investment_cost = 150000
security_effectiveness = 0.7

delay_months = 12
total_months = 24
discount_rate = 0.08

# Xac suat tan cong hang nam (gia dinh)
attack_probabilities = [0.005, 0.03, 0.25]

# Chay 3 lan voi seed khac nhau
seeds = [11, 22, 33]

# So lan mo phong cho moi kich ban
n_simulations = 10000

# ==========================================
# 3. HAM MO PHONG MONTE CARLO
# ==========================================

def simulate(probability, seed):

    rng = np.random.default_rng(seed)

    now_costs = np.zeros(n_simulations)
    delay_costs = np.zeros(n_simulations)

    # Xac suat su co theo thang
    monthly_probability = (
        1 - (1 - probability) ** (1 / 12)
    )

    for i in range(n_simulations):

        # Chi phi dau tu ngay tai thang 0
        now_total = investment_cost

        # Phuong an tri hoan chua dau tu
        delay_total = 0.0

        for month in range(total_months):

            # Tao su co ngau nhien
            attacked = rng.random() < monthly_probability

            # He so chiet khau
            discount = (
                1 + discount_rate
            ) ** (-month / 12)

            if attacked:

                # Lay ngau nhien thiet hai that tu VCDB
                loss = rng.choice(losses)

                # Trien khai ngay
                now_total += (
                    loss
                    * (1 - security_effectiveness)
                    * discount
                )

                # Tri hoan
                if month < delay_months:
                    delay_total += loss * discount
                else:
                    delay_total += (
                        loss
                        * (1 - security_effectiveness)
                        * discount
                    )

            # Chi phi dau tu sau 12 thang
            if month == delay_months:
                delay_total += investment_cost * discount

        now_costs[i] = now_total
        delay_costs[i] = delay_total

    return now_costs, delay_costs


# ==========================================
# 4. CHAY THUC NGHIEM
# ==========================================

start_time = time.perf_counter()

results = []

for probability in attack_probabilities:

    for seed in seeds:

        now, delay = simulate(probability, seed)

        now_mean = np.mean(now)
        delay_mean = np.mean(delay)

        decision = (
            "Deploy Now"
            if now_mean < delay_mean
            else "Delay"
        )

        results.append({
            "Attack_Probability": probability,
            "Seed": seed,
            "Deploy_Now_Cost": now_mean,
            "Delay_Cost": delay_mean,
            "Decision": decision,
            "Savings": abs(now_mean - delay_mean)
        })

results_df = pd.DataFrame(results)

runtime = time.perf_counter() - start_time

print("\n===== KET QUA MONTE CARLO =====")
print(results_df.to_string(index=False))

print("\nThoi gian chay:", round(runtime, 2), "giay")

# ==========================================
# 5. LUU KET QUA
# ==========================================

output_dir = project_dir / "outputs"
output_dir.mkdir(exist_ok=True)

results_df.to_csv(
    output_dir / "monte_carlo_results.csv",
    index=False,
    encoding="utf-8-sig"
)

# ==========================================
# 6. VE BIEU DO SO SANH
# ==========================================

summary = results_df.groupby(
    "Attack_Probability"
)[["Deploy_Now_Cost", "Delay_Cost"]].mean()

summary.plot(
    kind="bar",
    figsize=(10, 6)
)

plt.title("Monte Carlo: Deploy Now vs Delay")
plt.xlabel("Annual Attack Probability")
plt.ylabel("Expected Total Cost (USD)")
plt.xticks(rotation=0)
plt.legend(["Deploy Now", "Delay"])
plt.tight_layout()

plt.savefig(
    output_dir / "monte_carlo_comparison.png",
    dpi=200
)

plt.show()

print("\n===== HOAN THANH =====")
print("Da luu monte_carlo_results.csv")
print("Da luu monte_carlo_comparison.png")
