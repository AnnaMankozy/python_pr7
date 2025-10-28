def Open(file_name, mode):
    try:
        file = open(file_name, mode)
    except:
        print("File", file_name, "wasn't opened!")
        return None
    else:
        print("File", file_name, "was opened!")
        return file

file1_name = "TF16_1.txt"
file2_name = "TF16_2.txt"

file_1_w = Open(file1_name, "w")
if file_1_w != None:
    file_1_w.write("Early elephants ate amazing green apples under enormous trees. Interesting iguanas observed orange owls eating unusual insects!")
    print("Information was successfully added to TF16_1.txt!")
    file_1_w.close()
    print("File TF16_1.txt was closed!")

file_2_r = Open(file1_name, "r")
file_2_w = Open(file2_name, "w")

vowels = "AEIOUYaeiouy"

if file_2_r != None and file_2_w != None:
    text = file_2_r.read()

    for ch in ",.!?-":
        text = text.replace(ch, " ")

    for word in text.split():
        if word[0] in vowels:
            file_2_w.write(word + '\n')

    file_2_r.close()
    file_2_w.close()
    print("Words starting with a vowel were written to TF16_2.txt.")
    print("Files were closed!")

print("\nNew sequence (words starting with a vowel):")
file_3_r = Open(file2_name, "r")

if file_3_r != None:
    for line in file_3_r.read().split():
        print(line)
    print("File TF16_2.txt was closed!")
    file_3_r.close()