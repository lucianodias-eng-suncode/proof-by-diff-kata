def paginate(items, page, size):
    """Return one page of items; pages start at 1."""
    if page < 1 or size < 1:
        raise ValueError("page and size must be positive")
    start = (page - 1) * size
    return items[start:start + size]
