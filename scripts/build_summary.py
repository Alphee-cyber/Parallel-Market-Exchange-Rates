import csv
import json

dict_list = []

# I open the csv and create a list of dictionaries(dict_list) with each row being a dictionary [Headers are keys and cells values]
with open("../data/raw/rates.csv", 'r', newline="") as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        dict_list.append(row)



# Create a function get_values that takes the list of dictionaries and requested key and returns a list of all contained values that match the key.

def get_values(list_of_dicts, key):
    list_of_dates = []
    for row in list_of_dicts:
        x = row.get(key)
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
    specified_currency_list = [row for row in list_of_dicts if row.get('currency') == currency.upper()]
    return specified_currency_list

# Uses the specified recency(in this case the latest) to find all rows from that specific date and populates a list of dictionaries with only those rows
# will replace 1 with a variable
specified_date_rows = [date_row for date_row in dict_list if date_row.get('date') == find_ordered_date(get_values(dict_list, 'date'), 1)]



# Runs currency_finder function on already filtered date rows in order to find all rows that meet both date and currency reqs
matched_rows = currency_finder(specified_date_rows, 'USD')

# takes a list of dictionaries and the rate requested e.g. 'buy-rate' and first populates a list with all dictionaries that have a value for the requested_rate key
# populates a new list with only the float values of the requested key and returns that list
def rate_converter(dict_list, requested_rate):
    list_of_floating_rates = []
    for row in dict_list:
        val = row.get(requested_rate)
        if val is not None and str(val).strip() != '':
            list_of_floating_rates.append(float(val))
    return list_of_floating_rates

#Finds the average and returns it as a rounded float
def average_finder(dict_list, requested_rate):
    list_of_floats = rate_converter(dict_list, requested_rate)
    quantity = len(list_of_floats)
    if quantity == 0:
        return None
    total = 0
    for rate in list_of_floats:
        total += rate
    return round(total/quantity, 2)








#Finds all unique currencies present on the latest date (not just USD).
#Gets the value of the key currency
beta = get_values(specified_date_rows, 'currency')
#filters for only all unique values
latest_currencies = dates_ordered(beta)

currency1 = 'USD'
currency2 = 'EUR'


latest_currency1_rows = currency_finder(specified_date_rows, currency1)
latest_currency2_rows = currency_finder(specified_date_rows, currency2)

def observation_count(dict_list, key, second_key=''):
    searched_keys = [value for value in dict_list if value.get(key) not in (None, '')]
    if second_key.strip() != '':
        second_earched_keys = [value for value in dict_list if value.get(second_key) not in (None, '')]
        return len(searched_keys) + len(second_earched_keys)
    return len(searched_keys)
#usd buy_rate average
usd_buy = average_finder(latest_currency1_rows, 'buy_rate')
#usd sell_rate average
usd_sell = average_finder(latest_currency1_rows, 'sell_rate')
#usd observation count
print(observation_count(latest_currency1_rows, 'sell_rate', 'buy_rate'))

#Loop through currencies calculate buy_rate sell_rate averages and observation counts using your existing helper functions.

#Stores the results in a single nested dictionary (latest_date and currencies).
summary = {'Latest_date': find_ordered_date(get_values(dict_list, 'date'), 1),
           'Currency': {
               'USD':{
                   'buy_avg': average_finder(latest_currency1_rows, 'buy_rate'),
                   'buy_count': observation_count(latest_currency1_rows, 'buy_rate'),
                   'sell_avg': average_finder(latest_currency1_rows, 'sell_rate'),
                   'sell_count': observation_count(latest_currency1_rows, 'sell_rate'),
               },
               'EUR':{
                    'buy_avg': average_finder(latest_currency2_rows, 'buy_rate'),
                   'buy_count': observation_count(latest_currency2_rows, 'buy_rate'),
                   'sell_avg': average_finder(latest_currency2_rows, 'sell_rate'),
                   'sell_count': observation_count(latest_currency2_rows, 'sell_rate'),

               }
           }
}
with open('../data/processed/summary.json', 'w') as f:
    json.dump(summary, f, indent=2)
#Writes that dictionary to summary.json using json.dump(..., indent=2).