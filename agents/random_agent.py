import numpy as np

class RandomAgent:
    def choose_action(self):
        choice = np.random.choice([0,1,2])
        return choice