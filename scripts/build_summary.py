import csv
from builtins import open, print
dict_list = []

# I open the csv and create a list of dictionaries(dict_list) with each row being a dictionary [Headers are keys and cells values]
with open("../data/rates.csv", 'r', newline="") as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        dict_list.append(row)



# Create a function date that takes the list of dictionaries and returns a list of all contained dates.

def date(list_of_dicts):
    list_of_dates = []
    for dict in list_of_dicts:
        x = dict.get("date")
        list_of_dates.append(x)
    return list_of_dates



# Takes list of dates and returns all unique ones in descending order
def dates_ordered(date_list):
    return sorted(set(date_list), reverse=True)


#Finds and returns a date from the ordered date list based on requested position
def find_ordered_date(date_list, num):
    x = dates_ordered(date_list)
    return x[num-1]

# Searches for a requested currency in the list of dictionaries and returns a list of dictionaries containing only the requested currency
def currency_finder(list_of_dicts, currency):
    specified_currency_list = [dict for dict in list_of_dicts if dict.get('currency') == currency.upper()]
    return specified_currency_list

# Uses the specified recency(in this case the latest) to find all rows from that specific date and populates a list of dictionaries with only those rows
# will replace 1 with a variable
specified_date_rows = [date_row for date_row in dict_list if date_row.get('date') == find_ordered_date(date(dict_list), 1)]

# Runs currency_finder function on already filtered date rows in order to find all rows that meet both date and currency reqs
matched_rows = currency_finder(specified_date_rows, 'USD')

# takes a list of dictionaries and the rate requested e.g. 'buy-rate' and first populates a list with all dictionaries that have a value for the requested_rate key
# populates a new list with only the float values of the requested key and returns that list
def rate_converter(dict_list, requested_rate):
    requested_rate_list = [dict for dict in dict_list if dict.get(requested_rate) != '']
    list_of_floating_rates = []
    for dictionary in requested_rate_list:
        list_of_floating_rates.append(float(dictionary.get(requested_rate)))
    return list_of_floating_rates

#Finds the average and returns it as a rounded float
def average_finder(dict_list, requested_rate):
    list_of_floats = rate_converter(dict_list, requested_rate)
    quantity = len(list_of_floats)
    if quantity == 0:
        return None
    sum = 0
    for float in list_of_floats:
        sum += float
    return round(sum/quantity, 2)




#The latest date found.
print(find_ordered_date(dates_ordered(date(dict_list)), 1))

#How many valid USD buy-rate observations contributed to the average.
print(len(rate_converter(currency_finder(dict_list, 'USD'),'buy_rate')))

#The average USD buying rate (or a clear message if there are zero valid observations—avoid dividing by zero)
print(average_finder(currency_finder(dict_list, 'USD'), 'buy_rate'))