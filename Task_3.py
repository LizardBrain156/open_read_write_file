files = ["1.txt", "2.txt", "3.txt"]

with (open("result.txt", "w", encoding="utf-8") as f,
      open("1.txt", "r", encoding="utf-8") as f1,
      open("2.txt", "r", encoding="utf-8") as f2,
      open("3.txt", "r",  encoding="utf-8") as f3):
    file1 = f1.readlines()
    file2 = f2.readlines()
    file3 = f3.readlines()
    f1_length = len(file1)
    f2_length = len(file2)
    f3_length = len(file3)
    tup1 = [files[0], f1_length, file1]
    tup2 = [files[1], f2_length, file2]
    tup3 = [files[2], f3_length, file3]
    all_files = [tup1, tup2, tup3]
    all_files.sort(key=lambda x: x[1])
    for name, length, content in all_files:
        f.write(f"{name}\n{length}\n")
        f.writelines(content)
        f.write("\n")