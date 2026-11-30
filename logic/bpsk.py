from logic.modulation import Modulation


class BPSK(Modulation):
    width = 1
    mapping = {"0": -1+0j, "1": 1+0j}
