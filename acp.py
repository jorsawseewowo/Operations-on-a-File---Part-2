with open("Sample_File.txt", "w") as f:
    f.write("My name is Andres and I enjoy coding.")

with open("Sample_File.txt", "r") as f:
    words = f.read().split()
    print(words)

try:
    with open("my_file.txt", "x") as f:
        f.write("My name is Andres and I enjoy coding.")
except FileExistsError:
    with open("my_file.txt", "r") as f:
        f.read()


with open("my_file.txt") as fp:
    data1 = fp.read()
with open("Sample_File.txt") as fp:
    data2 = fp.read()
data1 += "\n" + data2
print("Merging two files....")
with open("MergedFile.txt", "w") as fp:
    fp.write(data1)