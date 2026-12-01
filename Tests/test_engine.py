from game.game_engine import GameEngine

game = GameEngine()

tests = [
    ((1, 0), 0, (0, -1)),
    ((1, 0), 1, (1, 0)),
    ((1, 0), 2, (0, 1)),

    ((0, -1), 0, (-1, 0)),
    ((0, -1), 1, (0, -1)),
    ((0, -1), 2, (1, 0)),

    ((-1, 0), 0, (0, 1)),
    ((-1, 0), 1, (-1, 0)),
    ((-1, 0), 2, (0, -1)),

    ((0, 1), 0, (1, 0)),
    ((0, 1), 1, (0, 1)),
    ((0, 1), 2, (-1, 0)),
]

for direction, action, expected in tests:
    game.direction = direction
    game.take_action(action)

    if game.direction == expected:
        print("PASS")
    else:
        print(f"FAIL: Facing {direction}, action {action}")
        print(f"Expected {expected}, got {game.direction}")

    game.snake = [(9, 5), (8, 5), (7, 5)]
    game.direction = (1, 0)
    game.food = (5, 5)

    print(game.get_observation())
    game.reset()
