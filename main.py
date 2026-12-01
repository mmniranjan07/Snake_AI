import pygame

from game.game_engine import GameEngine
from game.renderer import Renderer


def main():
    game = GameEngine(width=15, height=15)
    renderer = Renderer(game)
    # Speed settings
    MOVE_DELAY = 300  # milliseconds per logical move
    renderer.move_duration = MOVE_DELAY
    running = True
    last_move_time = pygame.time.get_ticks()
    # Stores one upcoming turn
    pending_direction = None
    while running:
        # =========================
        # Handle keyboard / events
        # =========================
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

                # Determine requested direction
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

                # Allow only one buffered turn per movement tick
                if new_direction is not None and pending_direction is None:
                    opposite = (
                        -game.direction[0],
                        -game.direction[1]
                    )
                    if new_direction != opposite:
                        pending_direction = new_direction

        # =========================
        # Update game
        # =========================

        current_time = pygame.time.get_ticks()
        if not game.game_over:
            if current_time - last_move_time >= MOVE_DELAY:
                # Save old positions for animation
                renderer.begin_move()
                # Apply buffered turn
                if pending_direction is not None:
                    game.change_direction(pending_direction)
                    pending_direction = None
                # Perform logical movement
                game.move()
                last_move_time = current_time

        # =========================
        # Render
        # =========================
        renderer.render()
        # Render at 60 FPS
        renderer.clock.tick(60)
    renderer.close()

if __name__ == "__main__":
    main()