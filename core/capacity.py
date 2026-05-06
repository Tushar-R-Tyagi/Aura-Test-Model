def is_active(employee, t):
    """
    Check if an employee is active at time t
    """

    # Employee has joined
    joined = employee["join_month"] <= t

    # Employee has not left yet
    not_left = (
        employee["exit_month"] is None or employee["exit_month"] > t
    )

    return joined and not_left


def get_capacity(employees, t):
    """
    Calculate total available capacity at time t
    """

    total_capacity = 0

    for employee in employees:
        if is_active(employee, t):
            total_capacity += employee["capacity"]

    return total_capacity

employees = [
    {"join_month": 1, "exit_month": None, "capacity": 1.0},
    {"join_month": 2, "exit_month": 5, "capacity": 1.0},
    {"join_month": 6, "exit_month": None, "capacity": 1.0},
]
# Test cases
print(get_capacity(employees, 1))  # Expected: 1.0
print(get_capacity(employees, 3))  # Expected: 2.0
print(get_capacity(employees, 6))  # Expected: 2.0