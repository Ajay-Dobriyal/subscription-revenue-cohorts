from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"


def main():
    rng = np.random.default_rng(68)
    n = 900
    start = rng.integers(0, 12, n)
    plan = rng.choice(["Basic", "Pro", "Business"], n, p=[.48, .38, .14])
    price = pd.Series(plan).map({"Basic": 19, "Pro": 59, "Business": 149}).to_numpy()
    lifetime = np.clip(rng.geometric(.10, n), 1, 24)
    customers = pd.DataFrame({"cohort_month": start, "plan": plan, "mrr": price, "lifetime_months": lifetime})
    records = []
    for row in customers.itertuples(index=False):
        for age in range(min(int(row.lifetime_months), 12 - int(row.cohort_month))):
            records.append((int(row.cohort_month), age, row.plan, float(row.mrr)))
    active = pd.DataFrame(records, columns=["cohort_month", "age_month", "plan", "mrr"])
    sizes = customers.groupby("cohort_month").size().rename("cohort_size")
    counts = active.groupby(["cohort_month", "age_month"]).size().rename("active_subscribers")
    retention = counts.reset_index().join(sizes, on="cohort_month")
    retention["retention_rate"] = retention.active_subscribers / retention.cohort_size
    active["calendar_month"] = active.cohort_month + active.age_month
    monthly = active.groupby("calendar_month", as_index=False).agg(active_subscribers=("mrr", "size"), mrr=("mrr", "sum"))
    matrix = retention.pivot(index="cohort_month", columns="age_month", values="retention_rate")
    OUT.mkdir(exist_ok=True)
    retention.to_csv(OUT / "cohort_retention.csv", index=False)
    monthly.to_csv(OUT / "monthly_active_and_mrr.csv", index=False)
    fig, ax = plt.subplots(figsize=(9, 5))
    image = ax.imshow(matrix, aspect="auto", vmin=0, vmax=1, cmap="Blues")
    ax.set(title="Monthly cohort retention (synthetic)", xlabel="Months since signup", ylabel="Signup cohort month")
    ax.set_xticks(range(len(matrix.columns)), matrix.columns)
    ax.set_yticks(range(len(matrix.index)), matrix.index + 1)
    fig.colorbar(image, ax=ax, label="Retention rate")
    fig.tight_layout()
    fig.savefig(OUT / "retention_heatmap.png", dpi=150)
    plt.close(fig)
    print(monthly.to_string(index=False))


if __name__ == "__main__":
    main()
