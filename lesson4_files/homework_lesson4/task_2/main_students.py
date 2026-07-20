import csv

def read_students(filename):
    with open(filename,"r",encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            print('Student:', row['name'], '(' + row['age'] + ')')
read_students('students.csv')