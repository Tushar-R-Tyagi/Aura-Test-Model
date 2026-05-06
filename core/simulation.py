from core.capacity import get_capacity
from core.demand import get_demand

def simulate(employees, projects, months=12):
    results = []

    for t in range(1, months + 1):
        capacity = get_capacity(employees, t)
        demand = get_demand(projects, t)
        gap = demand - capacity

        results.append({
            "month": t,
            "capacity": capacity,
            "demand": demand,
            "gap": gap
        })

    return results