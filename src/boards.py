width = 20
height = 10

direction = (1, 0)

snake = [(5, 3), (4, 3), (3, 3)]

snake_head = snake[0]
snake_head = (snake_head[0] + direction[0], snake_head[1] + direction[1])

snake = [snake_head] + snake[:-1]

for y in range(height):
    for x in range(width):
        if x == 0 or x == width - 1:
            print("#", end="")
        elif y == 0 or y == height - 1:
            print("#", end="")
        elif (x, y) == snake_head:
            print("O", end="")
        elif (x, y) in snake:
            print("o", end="")
        else:
            print(" ", end="")
    print()