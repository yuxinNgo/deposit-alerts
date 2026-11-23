def backoff_seconds(attempt: int, base: float = 2.0, cap: float = 60.0) -> float:
    if attempt < 1:
        raise ValueError("attempt must be >= 1")
    return min(cap, base * (2 ** (attempt - 1)))
