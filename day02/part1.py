file = open("./input.txt", "r")

program = file.readlines()[0].strip()


points = 'roygbv'

pos = 0


for color in program:
    pos += 1
    while (points[pos%6] != color):
        pos += 1
print(pos)

