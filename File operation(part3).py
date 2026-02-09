file = open("Codingal.txt", "r")
file2 = open("Codingal2.txt", "w")

for line in file.readlines():
    if not (line.startswith('Coding')):
        print(line)
        file2.write(line)

file.close()
file2.close()