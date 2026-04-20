diary = []

def log_activity(entry):
    diary.append(entry)

def get_dashboard():
    return {
        "total_entries": len(diary),
        "common_issue": "Pest",
        "monthly_cost": 4200
    }
