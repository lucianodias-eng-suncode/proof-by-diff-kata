def log_line(user, token):
    safe = "".join(c if c.isprintable() else "?" for c in user)[:64]
    return f"login user={safe} token=[REDACTED]"
