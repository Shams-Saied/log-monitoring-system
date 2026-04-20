from fastapi import APIRouter
from app.crud import fetch_logs
from app.services.processor import calculate_log_levels
from app.services.anomaly import is_error_spike

router = APIRouter()

@router.get("/")
def get_alerts():
    logs = fetch_logs()
    counts = calculate_log_levels(logs)

    error_count = counts.get("ERROR", 0)

    alerts = []
    if is_error_spike(error_count):
        alerts.append({
            "type": "ERROR_SPIKE",
            "message": f"High number of errors detected ({error_count})"
        })

    return {
        "log_counts": counts,
        "alerts": alerts
    }