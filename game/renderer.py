
import pygame


class Renderer:
    def __init__(self, game, cell_size=30):

        pygame.init()
        self.game = game
        self.cell_size = cell_size

        self.hud_height = 60

        self.board_width = game.width * cell_size
        self.board_height = game.height * cell_size

        self.width = self.board_width
        self.height = self.board_height + self.hud_height

        self.screen = pygame.display.set_mode(
            (self.width, self.height)
        )

        pygame.display.set_caption("Snake AI")

        self.clock = pygame.time.Clock()

        self.font = pygame.font.SysFont("Segoe UI", 24, bold=True)
        self.large_font = pygame.font.SysFont("Segoe UI", 42, bold=True)
        self.small_font = pygame.font.SysFont("Segoe UI", 18)

        # Colors
        self.background = (18, 22, 30)
        self.board_color = (23, 29, 38)
        self.hud_color = (30, 38, 50)

        self.snake_color = (40, 190, 120)
        self.head_color = (90, 245, 165)

        self.food_color = (255, 75, 90)
        self.text_color = (240, 245, 255)

        # Movement animation
        self.previous_snake = list(game.snake)
        self.move_started = pygame.time.get_ticks()
        self.move_duration = 300

    def begin_move(self):
        """
        Save the snake's previous positions
        before the engine updates its state.
        """

        self.previous_snake = list(self.game.snake)
        self.move_started = pygame.time.get_ticks()

    def draw_grid(self):

        board_rect = pygame.Rect(
            0,
            self.hud_height,
            self.board_width,
            self.board_height
        )

        pygame.draw.rect(
            self.screen,
            self.board_color,
            board_rect,
            border_radius=12
        )

    def get_animated_positions(self):

        elapsed = pygame.time.get_ticks() - self.move_started

        progress = min(elapsed / self.move_duration, 1)

        positions = []

        for i, (x, y) in enumerate(self.game.snake):

            current_x = (
                x * self.cell_size
                + self.cell_size // 2
            )

            current_y = (
                self.hud_height
                + y * self.cell_size
                + self.cell_size // 2
            )

            if i == 0:

                old_x, old_y = self.previous_snake[0]

            else:

                old_index = min(
                    i,
                    len(self.previous_snake) - 1
                )

                old_x, old_y = self.previous_snake[old_index]

            previous_x = (
                old_x * self.cell_size
                + self.cell_size // 2
            )

            previous_y = (
                self.hud_height
                + old_y * self.cell_size
                + self.cell_size // 2
            )

            # Head moves from its previous position
            # to its new position.
            if i == 0:

                start_x, start_y = previous_x, previous_y
                end_x, end_y = current_x, current_y

            # Body segments follow the previous
            # position of the segment ahead of them.
            else:

                ahead_x, ahead_y = self.previous_snake[i - 1]

                end_x = (
                    ahead_x * self.cell_size
                    + self.cell_size // 2
                )

                end_y = (
                    self.hud_height
                    + ahead_y * self.cell_size
                    + self.cell_size // 2
                )

                start_x, start_y = previous_x, previous_y

            visual_x = start_x + (end_x - start_x) * progress
            visual_y = start_y + (end_y - start_y) * progress

            positions.append(
                (int(visual_x), int(visual_y))
            )

        return positions

    def draw_snake(self):

        positions = self.get_animated_positions()

        radius = self.cell_size // 2 - 3
        thickness = radius * 2

        # Draw continuous body
        if len(positions) > 1:

            pygame.draw.lines(
                self.screen,
                self.snake_color,
                False,
                positions,
                thickness
            )

            # Rounded joints
            for pos in positions[1:]:

                pygame.draw.circle(
                    self.screen,
                    self.snake_color,
                    pos,
                    radius
                )

        # Draw head
        head = positions[0]

        pygame.draw.circle(
            self.screen,
            self.head_color,
            head,
            radius + 2
        )

        self.draw_eyes(head)

    def draw_eyes(self, head):

        cx, cy = head

        dx, dy = self.game.direction

        if dx == 1:
            eyes = [
                (cx + 5, cy - 5),
                (cx + 5, cy + 5)
            ]

        elif dx == -1:
            eyes = [
                (cx - 5, cy - 5),
                (cx - 5, cy + 5)
            ]

        elif dy == -1:
            eyes = [
                (cx - 5, cy - 5),
                (cx + 5, cy - 5)
            ]

        else:
            eyes = [
                (cx - 5, cy + 5),
                (cx + 5, cy + 5)
            ]

        for eye in eyes:

            pygame.draw.circle(
                self.screen,
                (20, 35, 30),
                eye,
                3
            )

    def draw_food(self):

        x, y = self.game.food

        cx = (
            x * self.cell_size
            + self.cell_size // 2
        )

        cy = (
            self.hud_height
            + y * self.cell_size
            + self.cell_size // 2
        )

        # Outer glow
        pygame.draw.circle(
            self.screen,
            (65, 35, 45),
            (cx, cy),
            self.cell_size // 2 - 1
        )

        # Main food orb
        pygame.draw.circle(
            self.screen,
            self.food_color,
            (cx, cy),
            self.cell_size // 3
        )

        # Highlight
        pygame.draw.circle(
            self.screen,
            (255, 190, 190),
            (cx - 3, cy - 4),
            3
        )

    def draw_hud(self):

        hud_rect = pygame.Rect(
            0,
            0,
            self.width,
            self.hud_height
        )

        pygame.draw.rect(
            self.screen,
            self.hud_color,
            hud_rect
        )

        # Title
        title = self.font.render(
            "SNAKE",
            True,
            self.head_color
        )

        self.screen.blit(
            title,
            (15, 15)
        )

        # Score
        score_text = self.font.render(
            f"SCORE  {self.game.score}",
            True,
            self.text_color
        )

        score_rect = score_text.get_rect(
            midright=(
                self.width - 15,
                self.hud_height // 2
            )
        )

        self.screen.blit(
            score_text,
            score_rect
        )

    def draw_game_over(self):

        overlay = pygame.Surface(
            (self.width, self.board_height),
            pygame.SRCALPHA
        )

        overlay.fill((0, 0, 0, 175))

        self.screen.blit(
            overlay,
            (0, self.hud_height)
        )

        title = self.large_font.render(
            "GAME OVER",
            True,
            self.food_color
        )

        subtitle = self.font.render(
            f"Final Score: {self.game.score}",
            True,
            self.text_color
        )

        restart = self.small_font.render(
            "Press R to restart",
            True,
            (200, 210, 220)
        )

        center_x = self.width // 2

        center_y = (
            self.hud_height
            + self.board_height // 2
        )

        self.screen.blit(
            title,
            title.get_rect(
                center=(center_x, center_y - 35)
            )
        )

        self.screen.blit(
            subtitle,
            subtitle.get_rect(
                center=(center_x, center_y + 15)
            )
        )

        self.screen.blit(
            restart,
            restart.get_rect(
                center=(center_x, center_y + 55)
            )
        )

    def render(self):

        self.screen.fill(self.background)

        self.draw_grid()
        self.draw_snake()
        self.draw_food()
        self.draw_hud()

        if self.game.game_over:
            self.draw_game_over()

        pygame.display.flip()

    def close(self):

        pygame.quit()
