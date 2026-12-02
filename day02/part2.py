from collections import Counter

file = open("./input.txt", "r")

program = file.readlines()[0].strip()


points = 'roygbv'

pos = 0

count = Counter(program)

while count.total():

    pos += 6
    while (count[points[pos%6]] == 0):
        pos -= 1

    count[points[pos%6]] -= 1

print(pos)