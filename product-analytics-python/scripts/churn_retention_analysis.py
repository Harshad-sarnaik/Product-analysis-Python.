"""
Churn & Retention Analysis (Illustrative)
- Input: orders.csv with columns [user_id, order_id, order_date]
- Output: prints retention by monthly cohort and simple churn signals
"""
import csv
from collections import defaultdict
from datetime import datetime

def parse_month(dt):
    d = datetime.strptime(dt, "%Y-%m-%d")
    return f"{d.year}-{d.month:02d}"

def cohort_retention(orders):
    first_cohort = {}
    activity = defaultdict(set)
    for o in orders:
        uid = o["user_id"]
        m = parse_month(o["order_date"])
        if uid not in first_cohort:
            first_cohort[uid] = m
        activity[m].add(uid)

    cohorts = defaultdict(lambda: defaultdict(int))
    users_by_cohort = defaultdict(set)
    for uid, c in first_cohort.items():
        users_by_cohort[c].add(uid)

    for month, users in activity.items():
        for c, cohort_users in users_by_cohort.items():
            active = len(users & cohort_users)
            cohorts[c][month] += active

    return cohorts, {c: len(u) for c, u in users_by_cohort.items()}

if __name__ == "__main__":
    orders = []
    try:
        with open("orders.csv", newline="") as f:
            r = csv.DictReader(f)
            for row in r:
                orders.append(row)
    except FileNotFoundError:
        print("Place an 'orders.csv' file alongside this script to run the analysis.")
        raise SystemExit(0)

    cohorts, cohort_sizes = cohort_retention(orders)
    print("Cohort sizes:", cohort_sizes)
    for c in sorted(cohorts.keys()):
        print(f"Cohort {c}:")
        for m in sorted(cohorts[c].keys()):
            print(f"  {m}: {cohorts[c][m]} active users")
