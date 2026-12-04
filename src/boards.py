
width = 20
height = 10

for y in range(height):
    for x in range(width):
        if x == 0 or x == width - 1:
            print("#", end="\n")
        elif y == 0 or y == height - 1:
            print("#", end="")
        else:
            print(" ", end="")