from config import MAX_PAGE_SIZE

ALLOWED_SORT_FIELDS = {"created_at", "updated_at", "priority", "deadline", "title"}


def clamp_limit(limit: int) -> int:
    if limit < 1:
        return 1
    return min(limit, MAX_PAGE_SIZE)


def resolve_sort_field(field: str) -> str:
    return field if field in ALLOWED_SORT_FIELDS else "created_at"


def completion_rate(completed: int, total: int) -> float:
    if total == 0:
        return 0.0
    return round((completed / total) * 100, 2)