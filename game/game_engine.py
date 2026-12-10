import random
import numpy as np

class GameEngine:
    def __init__(self, width=15, height=15):
        self.width = width
        self.height = height
        self.reset()

    def reset(self):
        self.snake = [(0,0)]
        self.direction = (1,0)
        self.score = 0
        self.game_over = False
        self.generate_food()

    def generate_food(self):
        available_positions = [(x, y) for x in range(self.width) for y in range(self.height) if (x, y) not in self.snake]

        if not available_positions:
            self.food = None
            self.game_over = True
            return

        self.food = random.choice(available_positions)

    def change_direction(self, new_direction):
        if new_direction not in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            return
        if new_direction == (-self.direction[0], -self.direction[1]):
            return
        self.direction = new_direction

    def move(self):
        # Move snake
        new_head = (self.snake[0][0] + self.direction[0], self.snake[0][1]+self.direction[1])
        eat = (self.food == new_head)
        if self.check_collision(new_head, eat):
            self.game_over = True
            return
        self.snake.insert(0, new_head)
        if not eat:
            self.snake.pop()
        if eat:
            self.score += 1
            self.generate_food()

    def check_collision(self, new_head, eat):
        x, y = new_head
        body = self.snake[:-1]
        if x < 0 or x >= self.width or y < 0 or y >= self.height:
            return True
        if eat:
            return False
        if new_head in body:
            return True
        return False

    def get_state(self):
        return {"snake": self.snake, "direction": self.direction, "food": self.food, "score": self.score, "game_over": self.game_over}

    def display(self):
        # Display board
        board = np.full((self.height, self.width), ".", dtype="<U1")
        for x, y in self.snake:
            board[y, x] = "S"

        if self.food is not None:
            x, y = self.food
            board[y, x] = "F"
        print(board)

    def take_action(self, action):
        if action == 0:
            matrix = np.array([[0,1],[-1,0]])
            og = np.array(self.direction)
            self.direction = tuple(np.dot(matrix, og))

        elif action == 1:
            pass

        elif action == 2:
            matrix = np.array([[0, -1], [1, 0]])
            og = np.array(self.direction)
            self.direction = tuple(np.dot(matrix, og))

        else:
            raise ValueError("Action must be 0, 1, or 2")

    def get_observation(self):
        head = self.snake[0]
        food = self.food
        x, y = head
        dx, dy = self.direction
        snake_len = len(self.snake)

        big_snake = 1 if snake_len >= 45 else 0
        small_snake = 1 if snake_len  <= 15 else 0
        med_snake = 1 if (snake_len > 15 and snake_len < 45) else 0

        forward = (dx, dy)
        left = (dy, -dx)
        right = (-dy, dx)
        back = (-dx, -dy)
        forward_pos = (x + forward[0], y + forward[1])
        left_pos = (x + left[0], y + left[1])
        right_pos = (x + right[0], y + right[1])

        def is_dangerous(pos):
            px, py = pos
            return int(px < 0 or px >= self.width or py < 0 or py >= self.height or pos in self.snake[:-1])

        danger_forward = is_dangerous(forward_pos)
        danger_left = is_dangerous(left_pos)
        danger_right = is_dangerous(right_pos)

        if food is not None:
            food_vector = (food[0] - x, food[1] - y)
            food_ahead = int(np.dot(food_vector, forward) > 0)
            food_behind = int(np.dot(food_vector, back) > 0)
            food_left = int(np.dot(food_vector, left) > 0)
            food_right = int(np.dot(food_vector, right) > 0)
            food_distance = np.sqrt((self.snake[0][0] - self.food[0]) ** 2 + (self.snake[0][1] - self.food[1]) ** 2)
            food_far = 1 if food_distance >= 8 else 0
            food_near = 1 if food_distance <= 3 else 0
            food_med = 1 if (food_distance < 8 and food_distance > 3) else 0
        else:
            food_ahead = 0
            food_behind = 0
            food_left = 0
            food_right = 0
            food_far = 0
            food_near = 0
            food_med = 0

        return [
            danger_forward,
            danger_left,
            danger_right,
            food_ahead,
            food_behind,
            food_left,
            food_right,
            food_far,
            food_med,
            food_near,
            big_snake,
            small_snake,
            med_snake
        ]

    def step(self, action):
        if self.game_over:
            return self.get_observation(), 0, True, {}

        old_score = self.score
        self.take_action(action)
        self.move()
        done = self.game_over

        if done:
            if len(self.snake) == self.width * self.height:
                reward = 100
            else:
                reward = -10
        elif old_score < self.score:
            reward = 10
        else:
            reward = -0.1

        info = self.get_state()
        obs = self.get_observation()

        return obs, reward, done, info