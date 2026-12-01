file = open("./input.txt", "r")

from collections import Counter

c = Counter(int(line.strip()) for line in file.readlines())

val = 1

for (num, count) in c.most_common()[::-1][:3]:
    val *= num
print(val)

