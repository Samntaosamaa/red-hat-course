import sys

if len(sys.argv) == 3:
    input_file = sys.argv[1]
    output_file = sys.argv[2]
else:
    input_file = input("Enter input filename: ")
    output_file = input("Enter output filename: ")

try:
    with open(input_file, "r") as file1:
        with open(output_file, "w") as file2:

            line = file1.readline()

            while line:
                file2.write(line)
                line = file1.readline()

    print("File copied successfully")

except OSError as e:
    print("Error:", e)