from datetime import datetime

t = open("rates.csv", "r")
print(t.read())
t.close
x = (datetime.today())
alpha = x.strftime("%Y-%m-%d")

with open("rates.csv", "a") as b:
    b.write(alpha + ",")
print("What source")
source_id = input()

if source_id.upper() == "A":
    source_id = "source_a"
elif source_id.upper() == "B":
    source_id = "source_b"
else:
    print("Are u sure bro?")


with open("rates.csv", "a") as b:
    b.write(source_id + ",")

currency = input("What currency?").upper()
with open("rates.csv", "a") as b:
    b.write(currency + ",")

buy = input("Buy rates")
with open("rates.csv", "a") as b:
    b.write(buy + ",")
sell = input("sell rates")
with open("rates.csv", "a") as b:
    b.write(sell + ",")
official = input("central bank rates")
with open("rates.csv", "a") as b:
    b.write(official)


with open("rates.csv") as rates:
     print(rates.read())