import pygame
from game.game_engine import GameEngine
from game.renderer import Renderer
from agents.random_agent import RandomAgent
from agents.q_learning_agent import QLearningAgent

def main():
    print("\nChoose Game Mode:")
    print("1. Human Player")
    print("2. Random AI")
    print("3. Q-Learning AI")

    mode = input("Enter choice: ")

    while mode not in ["1", "2", "3"]:
        mode = input("Invalid choice. Enter 1, 2 or 3: ")

    game = GameEngine(width=15, height=15)
    renderer = Renderer(game)

    # Initialize selected agent
    if mode == "2":
        agent = RandomAgent()

    elif mode == "3":
        agent = QLearningAgent(load_existing=True)
        agent.epsilon = 0
        print("Loaded trained Q-Learning model!")

    else:
        agent = None

    MOVE_DELAY = 200
    renderer.move_duration = MOVE_DELAY

    running = True
    last_move_time = pygame.time.get_ticks()
    pending_direction = None

    while running:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:

                if game.game_over:

                    if event.key == pygame.K_r:
                        game.reset()
                        renderer.previous_snake = list(game.snake)
                        renderer.move_started = pygame.time.get_ticks()
                        last_move_time = pygame.time.get_ticks()
                        pending_direction = None

                    continue

                if mode == "1":

                    if event.key == pygame.K_UP:
                        new_direction = (0, -1)
                    elif event.key == pygame.K_DOWN:
                        new_direction = (0, 1)
                    elif event.key == pygame.K_LEFT:
                        new_direction = (-1, 0)
                    elif event.key == pygame.K_RIGHT:
                        new_direction = (1, 0)
                    else:
                        new_direction = None

                    if new_direction is not None and pending_direction is None:

                        opposite = (
                            -game.direction[0],
                            -game.direction[1]
                        )

                        if new_direction != opposite:
                            pending_direction = new_direction

        current_time = pygame.time.get_ticks()

        if not game.game_over:

            if current_time - last_move_time >= MOVE_DELAY:

                renderer.begin_move()

                if mode == "1":

                    if pending_direction is not None:
                        game.change_direction(pending_direction)
                        pending_direction = None

                    game.move()

                else:

                    if mode == "2":
                        action = agent.choose_action()

                    else:
                        observation = game.get_observation()
                        action = agent.choose_action(observation)

                    game.step(action)

                last_move_time = current_time

        renderer.render()
        renderer.clock.tick(60)

    renderer.close()


if __name__ == "__main__":
    main()