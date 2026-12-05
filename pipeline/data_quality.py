import json
import re

# Data quality script

'''
Potential improvement for DQ checks:

- Generic checks:

- null check
- schema check
- duplicate check
- row_count check

- Meteor specific checks:

- year check
- mass check
- coordinate check

The idea is to have a collection of data quality checks that can be used for 'any' dataset.

'''

# defining file path:
# Relative path:
# file_path = "data/nasa-json-api/meteor_data.json"
# absolute_path:
file_path = r"/Users/gat-x131/Documents/GitHub/DE_Project/nasa-meteorite-pipeline/data/nasa-json-api/meteor_data.json"


# Null check:
def null_check(payload):
    ''' Simple null check -
    using for loop approach, it is much cleaner and we don't have to worry about iterating [i]

    using a while loop, this method goes through each element and the item inside that element.
    if conditions are met, the item is the result is appended into a list. Null checks each field.

    '''

    id_null_list = []

    ###### for loop approach: #####
    for record in payload:
        if record["id"] is None or record["id"].strip() == "":
            id_null_list.append(record["name"])


    ###### while loop approach: #####

    # i = 0
    # id_null_list = []

    # while i < len(payload):

        # test_list.append(payload[i]["name"]) # Brings i element, and the value for "name" key
        # test_list.append(payload[i]["recclass"]) # Brings i element, and the value for "reclass" key
        # test_list.append(payload[i]["id"]) # Brings i element, and the value for "id" key
        # if payload[i]["nametype"] is None or payload[i]["nametype"] == "":
        #     test_list.append(payload[i])


        # if payload[i]["id"] is None or payload[i]["id"].strip() == "":
        #     id_null_list.append(payload[i]["name"])
            # return f"No id found for meteor: {payload[i]["name"]}"
            # return f"No id found for meteor: {id_null_list}"

            # test_list.append(payload[i])

        # if payload[i]["recclass"].strip() is None or payload[i]["recclass"].strip() == "":
            # recclass_null_list.append(payload[i]["name"])
            # return f"No recclass founds for meteor: {payload[i]["name"]}"

        # i += 1
    # print(test_list)

    return f"No id found on meteors: {id_null_list}"


# Year check:
def year_check(payload):
    '''
    - This method checks if year key exist, if it doesn't,
    parses it and saves into a list

    - It also adds meteors that have year > 1800 into a separate list

    '''
    # print(type(payload))
    # Check if year key exist:


    no_year_list = []
    year_1800_2026 = []
    year_list = []

    for record in payload:
        if "year" not in record.keys():
            no_year_list.append(record['name'])
        elif int(record['year'][:4]) > 1800:
            year_1800_2026.append(record['name'])
        else:
            year_list.append(record['year'])

    # for years in year_list:
    #     if int(years[:4]) > 1800:
    #         year_1800_2026.append(years[:4])
            # print(years[:4])


    # return f"\n\nMeteors without years:\n\n{no_year_list}\n\nMeteors recorded from >1800:\n\n{year_1800_2026}\n\n"
    return f"\nMeteors without 'years': {no_year_list}\n"


# Mass check:
def mass_check(payload):
    '''
    - Check if the mass is in the right format i.e. not int or float in a string i.e. values [0-9]
    - push the meteor with the incorrect mass format into a list.
    '''

    # Testing key/value pairs
    # for record in payload:
        # print(type(record['mass']))

    no_mass_variable = []
    incorrect_mass_format = []
    negative_mass = []
    null_and_empty_values = []

    # This approach is one decision per record!
    for record in payload:
        # mass = record.keys() # brings the keys
        mass = record.get("mass")
        # print(f"mass: {mass}")
        # print(type(mass))

        # SPECIFIC GATES FIRST!! GENERAL GATES LAST!! - because of 'continue' we have to think of win conditions.


        # if mass variable is missing, we can record it then we move onto the next stage
        if mass is None:
            no_mass_variable.append(record["name"]) # obtain dictionary value for the key "name" and append to the list.
            continue

        # If 0, empty, null, or nan
        if mass is None or mass.strip() == "":
            # print(mass)
            null_and_empty_values.append(record["name"])
            continue

        # if format is wrong, append to the incorrect massformat list.
        try:
            float(mass) # converting the mass value to float, if it fails, it will go to the except block
        except(TypeError,ValueError): # not a bare except, we want to catch specific exeptions i.e. (TypeError,ValueError) Other errors such as: KeyError, IndexError, etc...
            incorrect_mass_format.append(record["name"])
            continue

        # check if negative values
        # try:
        #     float(mass) < 0
        # except(TypeError,ValueError):
        #     negative_mass.append(record["name"])
        #     continue

        if float(mass) <= 0:
            # print(mass)
            negative_mass.append(record["name"])
            continue




    return no_mass_variable, incorrect_mass_format, negative_mass, null_and_empty_values





# Using 'with open' to use all the methods above, this will go into a main function later
with open(file_path, "r") as f:
    data = json.load(f)
    # print(data[0]["year"])

    # print(data[0]["id"]) # Accessing the list first [] then dictionary keys ["keys"]
    # print(type(data))

    # method calls

    # print(null_check(data))
    # print(year_check(data))

    # Function call for mass check:
    mass_check_results = mass_check(data) # unfold return values into the variables
    print(f"\nMass variable missing: \n\n{mass_check_results[0]}, \n\nIncorrect mass format: \n\n{mass_check_results[1]}, \n\nNegative mass: \n\n{mass_check_results[2]}, \n\nNull or Empty mass values: \n\n{mass_check_results[3]}\n")





# # Coordinate check:
# def coord_check(payload):
#     pass

# # Failed files to qurantine:
# def quarantine_check(payload):




