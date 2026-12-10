import numpy as np
from game.game_engine import GameEngine
from agents.random_agent import RandomAgent
from agents.q_learning_agent import QLearningAgent

episodes = 500

def evaluate_agent(agent, agent_name):
    scores = []
    moves_survived = []

    for episode in range(episodes):
        env = GameEngine()
        observation = env.get_observation()
        done = False
        moves = 0

        while not done:
            if isinstance(agent, QLearningAgent):
                action = agent.choose_action(observation)
                next_observation, reward, done, info = env.step(action)
                observation = next_observation
            else:
                action = agent.choose_action()
                _, reward, done, info = env.step(action)

            moves += 1

        scores.append(info["score"])
        moves_survived.append(moves)

    print(f"\n========== {agent_name} RESULTS ==========")
    print(f"Average Score: {np.mean(scores):.2f}")
    print(f"Maximum Score: {np.max(scores)}")
    print(f"Average Moves: {np.mean(moves_survived):.2f}")
    print(f"Maximum Moves: {np.max(moves_survived)}")


# Evaluate Random Agent
random_agent = RandomAgent()
evaluate_agent(random_agent, "RANDOM AGENT")


# Evaluate trained Q-Learning Agent
q_agent = QLearningAgent(load_existing=True)
q_agent.epsilon = 0

evaluate_agent(q_agent, "Q-LEARNING AGENT")