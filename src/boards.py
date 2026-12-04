width = 20
height = 10

snake = [(5, 3), (4, 3), (3, 3)]

for y in range(height):
    for x in range(width):
        if x == 0 or x == width - 1:
            print("#", end="")
        elif y == 0 or y == height - 1:
            print("#", end="")
        elif (x, y) in snake:
            print("O", end="")
        else:
            print(" ", end="")
    print()