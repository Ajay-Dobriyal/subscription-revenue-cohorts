# Subscription Revenue and Cohort Analysis

A synthetic SaaS subscription dataset for studying cohort retention and recurring revenue. The analysis builds a monthly cohort-retention table and a monthly active-subscriber trend. All data is fictional and reproducible.

## Run
```bash
python -m pip install -r requirements.txt
python src/analyze.py
```

Outputs: cohort retention CSV, monthly active subscriber/revenue CSV, and a retention heatmap in `outputs/`.

## Definitions
A subscriber is active for signup month plus `lifetime_months - 1` subsequent months. Retention for cohort age *k* is active subscribers at age *k* divided by the original cohort size. Synthetic lifetimes are not a forecast; real analysis should define billing and cancellation rules explicitly.
