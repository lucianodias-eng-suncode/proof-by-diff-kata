def handle(job, events):
    try:
        return job()
    except Exception:
        return None
