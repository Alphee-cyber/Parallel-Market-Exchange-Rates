from datetime import datetime
import csv

def writedata(row):
    with open("raw/rates.csv", 'a', newline='') as csvfile:
        rowwriter = csv.writer(csvfile)
        rowwriter.writerow(row)

current_data = []

x = (datetime.today())
date = x.strftime("%Y-%m-%d")

current_data.append(date)


source_id = ''

while source_id.upper() not in ["A", "B"]:
    source_id = input("What source [A] [B]")
    if source_id.upper() == 'A':
        source = 'source_a'
    elif source_id.upper() == 'B':
        source = 'source_b'

current_data.append(source)
print(source)
print(current_data)


currency = input("What currency?").upper()

buy = input("Buy rates")

sell = input("sell rates")

official = input("central bank rates" + '\n')

current_data.append(currency)
current_data.append(buy)
current_data.append(sell)
current_data.append(official)

writedata(current_data)
with open('raw/rates.csv') as b:
    print(b.read())