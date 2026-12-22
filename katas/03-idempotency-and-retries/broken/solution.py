class Payments:
    def __init__(self):
        self.charges = []

    def charge(self, key, cents):
        self.charges.append(cents)
        return len(self.charges)
