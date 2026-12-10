import os
import numpy as np
from game.game_engine import GameEngine
from agents.q_learning_agent import QLearningAgent

env = GameEngine()
agent = QLearningAgent(load_existing=True)
agent.epsilon = 0.1

epochs = 100000
batch_scores = []
batch_moves = []

for epoch in range(epochs):
    env.reset()
    observation = env.get_observation()
    done = False
    score = 0
    moves = 0

    while not done:
        action = agent.choose_action(observation)
        nxt_obs, reward, done, info = env.step(action)
        agent.learn(observation, action, reward, nxt_obs, done)
        observation = nxt_obs
        moves += 1
        score = info["score"]

    batch_scores.append(score)
    batch_moves.append(moves)

    if (epoch + 1) % 100 == 0:
        print(f"Episodes: {epoch - 98}-{epoch + 1} | "f"Avg Score: {np.mean(batch_scores):.2f} | "f"Avg Moves: {np.mean(batch_moves):.2f} | "f"Epsilon: {agent.epsilon:.4f}")
        batch_scores.clear()
        batch_moves.clear()

    agent.epsilon = max(agent.epsilon_min, agent.epsilon * agent.epsilon_decay)

# Save trained Q-table
os.makedirs("models", exist_ok=True)
np.save("models/q_table.npy", agent.q_table)

print("\nTraining completed!")
print("Q-table saved successfully!")
