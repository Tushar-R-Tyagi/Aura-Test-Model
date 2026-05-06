HIRING_THRESHOLD = 1

def hiring_recommendation(gap, delay=2):
    if gap > HIRING_THRESHOLD:
        return f"Hire {int(gap)} people in {delay} months"
    return "No hiring needed"