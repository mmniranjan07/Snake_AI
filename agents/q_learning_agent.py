import numpy as np
import os

MODEL_PATH = os.path.join(os.path.dirname(__file__),"..","training","models","q_table.npy")

class QLearningAgent:
    def __init__(self, load_existing):
        if load_existing and os.path.exists(MODEL_PATH):
            self.q_table = np.load(MODEL_PATH)
        else:
            self.q_table = np.zeros((8192, 3))
        self.epsilon = 1.0
        self.epsilon_min = 0.1
        self.epsilon_decay = 0.995
        self.alpha = 0.1
        self.gamma = 0.9

    def get_state_index(self, observation):
        state_index = int("".join(map(str, observation)), 2)
        return state_index

    def choose_action(self, observation):
        state_index = self.get_state_index(observation)
        chance = np.random.rand()
        if chance < self.epsilon:
            move = np.random.choice([0,1,2])
        else:
            move = np.argmax(self.q_table[state_index])
        return move

    def learn(self, observation, move, reward, next_observation, done):
        next_state_index = self.get_state_index(next_observation)
        target = reward if done else reward + self.gamma * np.max(self.q_table[next_state_index])
        state_index = self.get_state_index(observation)
        self.q_table[state_index][move] += self.alpha * (target - self.q_table[state_index][move])
