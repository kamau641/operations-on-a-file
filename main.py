# PART 1 -- sneak peek
n = int(input("how many characters to preview? "))
file = open("class-notes.txt", "r")
print(file.read(n))
file.close()
print()

# PART 2 -- all lines as a list
file = open("class-notes.txt", "r")
lines = file.readlines()
file.close()
print("total lines:", len(lines))
for i in range(len(lines)):
    print(i + 1, "->", lines[i].strip())
print()

# PART 3 -- Filter lines
word = input("skip line starting with: ")
file = open("class-notes.txt", "r")
for line in file:
    if line.startswith(word)
    print(" skip ->", line.strip())
else:
    print("keep ->", line.strip())
file.close()
print()

# PART 4 -- Copy Odd Line to New File
file = open("class-note.txt", "r")
line = file.readline()
file.close()
out = open("odd-lines.txt", "w")
for i in range(0, len(lines), 2):
    out.write(lines[i])
out.close
print("Odd lines saved to odd-lines.txt")