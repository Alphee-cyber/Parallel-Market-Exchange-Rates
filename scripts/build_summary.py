import csv
from builtins import open, print
row_list = []

with open("../data/rates.csv", 'r', newline="") as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        row_list.append(row)

print(row_list)