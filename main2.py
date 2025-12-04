file1 = open("something1.txt", "r")
file2 = open("something2.txt", "w")

for line in file1.readlines():
    if (line.startswith('Coding')):
        print(line)
        file2.write(line)

file1.close()
file2.close()