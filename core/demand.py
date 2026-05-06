def is_project_active(project, t):
    return project["start_month"] <= t and project["end_month"] >= t

def get_demand(projects, t):
    active_projects = [p for p in projects if is_project_active(p, t)]
    return sum(p["demand"] for p in active_projects)