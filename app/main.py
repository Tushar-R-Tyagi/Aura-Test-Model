from core.simulation import simulate
from services.recommendation import hiring_recommendation
from utils.helpers import load_csv_as_dicts

employees = load_csv_as_dicts("data/employees.csv")
projects = load_csv_as_dicts("data/projects.csv")

results = simulate(employees, projects)

for r in results:
    rec = hiring_recommendation(r["gap"])
    print(f"Month {r['month']}: Gap={r['gap']} → {rec}")
