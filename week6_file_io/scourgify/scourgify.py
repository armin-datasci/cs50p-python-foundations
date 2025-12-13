import sys
import csv

if len(sys.argv) != 3:
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    else:
        # len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")


## Read a csv file-
input= sys.argv[1]
file_path = "E:/Routine/2- Data science track/0- CS50 Python/6- file IO/problem sets/scourgify/"

input_file = file_path + input

students_info = []
with open(input_file) as file:
    reader = csv.DictReader(file)
    for row in reader:
        name = row['name'].split(", ")
        house = row['house']
        students_info.append({'first':name[1], 'last':name[0], 'house':house})


## Write to a csv file-
output = sys.argv[2]
output_file = file_path + output

with open(output_file, "a", newline='') as file:
    writer = csv.DictWriter(file, fieldnames = ['first', 'last', 'house'])
    writer.writeheader()
    for student in students_info:
        writer.writerow(
            {'first':student['first'],
             'last':student['last'],
             'house':student['house']}
             )