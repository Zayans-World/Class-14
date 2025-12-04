file = open('Text.txt', 'r')
print(file.read())
file.close()

file = open('Text.txt', 'r')
print("\n Read in parts: \n")
print(file.read(8))
file.close()

file = open('Text.txt', 'a')
file.write("Now I am appending into the file.")
file.close()

