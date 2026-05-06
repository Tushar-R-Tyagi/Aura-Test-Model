def is_active(employee, t):
    return employee["join_month"] <= t and (
        employee["exit_month"] is None or employee["exit_month"] > t
    )

def get_capacity(employees, t):
    active = [e for e in employees if is_active(e, t)]
    return sum(e["capacity"] for e in active)