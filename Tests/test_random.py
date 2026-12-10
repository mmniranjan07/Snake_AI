from agents.random_agent import RandomAgent

agent = RandomAgent()

for i in range(10):
    print(agent.choose_action())