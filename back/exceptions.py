class SeedMissing(Exception):
    def __init__(self, seed_id, message="ERROR : Seed {} not in the database"):
        self.seed_id = seed_id
        self.message = message
        super().__init__(self.message.format(seed_id))

class WrongScatterPref(Exception):
    def __init__(self, sc_pref, message="ERROR : {} is not a scatter preference."):
        self.sc_pref = sc_pref
        self.message = message
        super().__init__(self.message.format(sc_pref))
