class Payments:
    def __init__(self):
        self.charges = []
        self._seen = {}

    def charge(self, key, cents):
        if key in self._seen:
            receipt, first = self._seen[key]
            if first != cents:
                raise ValueError("key reused with a different amount")
            return receipt
        self.charges.append(cents)
        self._seen[key] = (len(self.charges), cents)
        return len(self.charges)
