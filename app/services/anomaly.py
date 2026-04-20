def is_error_spike(error_count: int, threshold: int = 5) -> bool:
    return error_count > threshold