def paginate(items, page, size):
    """Return one page of items; pages start at 1."""
    start = page * size
    return items[start:start + size]
