def handle(job, events):
    try:
        return job()
    except Exception as error:
        events.append({"event": "job_failed", "error": type(error).__name__})
        raise
