import csv
from builtins import open, print
dict_list = []

with open("../data/rates.csv", 'r', newline="") as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        dict_list.append(row)

#print(dict_list)


def date(list_of_dicts):
    list_of_dates = []
    for dict in list_of_dicts:
        x = dict.get("date")
        list_of_dates.append(x)
    return list_of_dates


def dates_ordered(date_list):
    numerically_ordered_list = []
    for date in date_list:
        numerically_ordered_list.append(max(date_list))
        date_list.remove(max(date_list))
    return numerically_ordered_list

def find_ordered_date(date_list, num):
    x = dates_ordered(date_list)
    print(x)
    return x[num-1]
alpha = date(dict_list)
beta = dates_ordered(alpha)
print(alpha)
theta = find_ordered_date(alpha, 2)

print(theta)

def currency_finder(list_of_dicts, currency):
    specified_currency_list = [list for list in list_of_dicts if list.get('currency') == currency]
    return specified_currency_list



#alpha = date(row_list)
#print(dates_ordered(alpha))