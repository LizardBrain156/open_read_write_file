files = ["1.txt", "2.txt", "3.txt"]

all_files = []

for filename in files:
    with open(filename, "r", encoding="utf-8") as f:
        content = f.readlines()
        length = len(content)
        all_files.append([filename, length, content])

all_files.sort(key=lambda x: x[1])

with open("result.txt", "w", encoding="utf-8") as result:
    for name, length, content in all_files:
        result.write(f"{name}\n{length}\n")
        result.writelines(content)
        result.write("\n")
