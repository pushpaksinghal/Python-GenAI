# Problem 25: Session Expiry Simulation with OrderedDict
# Remove oldest session when capacity is exceeded.

from collections import OrderedDict

class SessionStore:
    def __init__(self, max_sessions):
        self.store = OrderedDict()
        self.max = max_sessions

    def add_session(self, user):
        if user in self.store:
            self.store.move_to_end(user)
        else:
            if len(self.store) >= self.max:
                oldest = next(iter(self.store))
                self.store.popitem(last=False)
                print(f"Expired: {oldest}")
            self.store[user] = True

ss = SessionStore(3)
for user in ["U1", "U2", "U3", "U4"]:
    ss.add_session(user)
# Expected: Expired: U1
