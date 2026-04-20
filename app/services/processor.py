from collections import Counter

def calculate_log_levels(logs):
    levels = [log["level"] for log in logs]
    return Counter(levels)