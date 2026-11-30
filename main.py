
import pygame

from game.game_engine import GameEngine
from game.renderer import Renderer


def main():

    # Create game
    game = GameEngine(width=15, height=15)

    # Create renderer
    renderer = Renderer(game)

    # Difficulty / speed
    MOVE_DELAY = 300  # milliseconds per move

    renderer.move_duration = MOVE_DELAY

    running = True

    last_move_time = pygame.time.get_ticks()

    while running:

        # -------------------------
        # Handle events
        # -------------------------

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_UP:
                    game.change_direction((0, -1))

                elif event.key == pygame.K_DOWN:
                    game.change_direction((0, 1))

                elif event.key == pygame.K_LEFT:
                    game.change_direction((-1, 0))

                elif event.key == pygame.K_RIGHT:
                    game.change_direction((1, 0))

                elif event.key == pygame.K_r and game.game_over:

                    game.reset()

                    renderer.previous_snake = list(game.snake)

                    renderer.move_started = pygame.time.get_ticks()

                    last_move_time = pygame.time.get_ticks()

        # -------------------------
        # Update game
        # -------------------------

        current_time = pygame.time.get_ticks()

        if not game.game_over:

            if current_time - last_move_time >= MOVE_DELAY:

                renderer.begin_move()

                game.move()

                last_move_time = current_time

        # -------------------------
        # Render
        # -------------------------

        renderer.render()

        # 60 FPS rendering
        renderer.clock.tick(60)

    # -------------------------
    # Exit
    # -------------------------

    renderer.close()


if __name__ == "__main__":
    main()

