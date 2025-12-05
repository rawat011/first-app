import csv

with open("files/data.csv", "r") as f:
    reader = list(csv.reader(f))

city = input("Enter city: ")
for row in reader[1:]:
    if city == row[0]:
        print(row[1])