# import modules
import math
import os
import csv
from datetime import datetime
import sys
import re
import matplotlib.pyplot as plt


def is_number(w):
    """Take in a number and check if it is really a number"""
    try:
        val = float(w)
        if math.isinf(val) or val != val:
            return False
        return True
    except ValueError:
        return False

def cleanup(stripped_name:str):
    """Takes in the stripped name. keep letters, numbers and underscores only"""
    return re.sub(r'[^A-Za-z0-9_]', '', stripped_name)


def check_file(filename):
    """Takes in the filename and checks if it exists"""
    return os.path.exists(filename)

def get_valid_age(child_name, prompt_age_months, prompt_age_years):
    """Asks the user for a number representing the age and checks for validity up to 3 attempts"""
    attempts = 1
    while attempts <= 3:
        print(prompt_age_months)
        print(prompt_age_years)
        print(f" What is {child_name}'s age?")
        age = input()
        age = age.strip()

        if is_number(age) and float(age) > 0:
            return age
        else:
            print(f"You entered {age}")
            print("Please enter a number above zero")
            attempts += 1

    print("You have reached the maximum allowed attempts. Abort…")
    return None
def get_valid_ageunit(prompt_unit, age_unit_allowed):
    """prompts the user for age unit and checks for validity up to 3 attempts"""
    attempts = 1
    MAX = 3
    while attempts <= MAX:
        print(prompt_unit)
        unit_raw = input()
        unit = unit_raw.strip().lower()
        age_unit = age_unit_allowed.get(unit)
        if age_unit:
            return age_unit
        else:
            print(f"You entered {unit_raw} for the unit")
            attempts += 1
    print("You have reached the maximum allowed attempts. Aborting…")
    return None

def input_age(name, age_unit_allowed):
    """prompt the user for age and unit, validate and return,
    calls two helper functions to validate age and unit"""

    prompt_age_months = "Enter age in months if it is below 3 years (e.g., 24)"
    prompt_age_years = "Enter child's age in years if the age is 3 years or above (e.g., 3)"
    prompt_unit = "Is this in months or years? (m/y)"
    attempts = 1
    MAX = 3
    while attempts <= MAX:
        age = get_valid_age(name, prompt_age_months, prompt_age_years)
        if age is None:
            return None

        age_unit = get_valid_ageunit( prompt_unit, age_unit_allowed)
        if age_unit is None:
            return None

        if float(age) > 36 and age_unit == 'm':
            print("The age in months cannot be equal to or greater than 36")
            attempts += 1
            continue

        return age, age_unit

    print("You have reached the maximum allowed attempts")
    print("The age in months cannot be greater than or equal to 36")
    return None
def get_measure(name,measure_prompt):
    """Measurement input loop. called in input_hlmeasure"""
    print("DEBUG name:", repr(name))
    attempts = 1
    MAX=3
    while attempts <= MAX:
        print(measure_prompt.format(name), end=' ')
        measure_raw = input()
        measure = measure_raw.strip()
        if is_number(measure) and float(measure) > 0:
            return float(measure)  # valid number
        else:
            print(f"You entered {measure_raw}. Please enter a number that is greater than zero.")
            attempts += 1
    print("Too many invalid number attempts. Aborting...")
    return None

def get_measureunit(measure_unit_allowed):
    """Unit-selection loop. called in input_hlmeasure"""
    # Unit-selection loop
    unit_prompt = "Is that in cm or inches? (cm/inch)"
    attempts = 1
    while attempts <= 3:
        print(unit_prompt)
        unit_raw = input()
        unit = unit_raw.strip().lower()
        unit = measure_unit_allowed.get(unit)
        if unit is not None:
            return unit
        else:
            print(f"You entered {unit_raw}. Please enter 'cm' or 'inch'.")
            attempts += 1
    print("Too many invalid unit attempts. Aborting...")
    return None

def input_hlmeasure(name, measure_unit_allowed, age_unit):
    """
    Prompt for a length or height measurement and its unit.calls 2 helper functions.

    Returns:
        (measure, measure_unit) tuple, or None if the user cancels.
    """
    # Numeric entry loop
    if age_unit == 'm':
        measure_prompt = "{}'s length (numeric): "
    else:
        measure_prompt = "{}'s height (numeric): "

    measure = get_measure(name,measure_prompt)
    if measure is None:
        return None
    # Unit-selection loop
    measure_unit = get_measureunit(measure_unit_allowed)
    if measure_unit is None:
        return None

    return measure, measure_unit

def input_weight(name, weight_unit_allowed):
    """ Prompt for weight and its unit, validate and return"""
    weight_prompt = f"Please enter {name}'s weight (number):"
    attempts = 1
    MAX = 3

    while attempts <= MAX:
        print(weight_prompt)
        weight_raw = input()
        weight = weight_raw.strip()
        if is_number(weight) and float(weight) > 0:
            weight = float(weight)
            break
        
        print(f"You entered {weight_raw}. Please enter a valid positive number.")
        attempts += 1

    if attempts > MAX:
        print("You have exceeded the maximum allowed attempts. Abort…")
        return None

    attempts = 1
    unit_prompt = "What is the unit (kg/lb)?"

    while attempts <= MAX:
        print(unit_prompt)
        raw_unit = input()
        key = raw_unit.strip().lower()
        unit = weight_unit_allowed.get(key)
        if unit is not None:
            return weight, unit
        else:
            print(f"You entered {raw_unit}. Please enter a valid unit.")
            attempts += 1

    print("You have reached the maximum attempts allowed")
    print("The program is ending")
    return None


def save_to_file(child_data, age, age_unit, measure, measure_unit, weight, weight_unit):
    """ Save a row of data to the CSV file."""
    date_time = datetime.now().isoformat()
    input_row = [date_time, age, age_unit, measure, measure_unit, weight, weight_unit]
    writer = csv.writer(child_data, delimiter='|')
    writer.writerow(input_row)
    return input_row

def obtain_data(name, child_data, answer_allowed, age_unit_allowed, measure_unit_allowed, weight_unit_allowed):
    """ Obtain data from user and save to file"""
    
    #prompt the user if they want to add data here
    answer_raw =input("Do you want to add data? (y/n) ")
    answer=answer_allowed.get(answer_raw.strip().lower())
    attempts = 1

    MAX=3
    print("Debugging 'name':", repr(name) )
    while True:
        if answer == "y" :
               
            age, age_unit = input_age(name, age_unit_allowed)
            measure, measure_unit = input_hlmeasure(name, measure_unit_allowed, age_unit)
            weight, weight_unit = input_weight(name, weight_unit_allowed)
        
            save_to_file(child_data, age, age_unit, measure, measure_unit, weight, weight_unit)
        
            print("Do you want to add more data? (y/n)")
            answer_raw = input()
            answer = answer_allowed.get(answer_raw.strip().lower())
            continue
        
        elif answer is None and attempts < MAX:
            print(f"You entered '{answer_raw}'.")
            print("Please enter y or n.")
            print("Do you want to add more data? (y/n)")
            answer_raw = input()
            answer = answer_allowed.get(answer_raw.strip().lower())
            attempts += 1
            continue
        elif answer == 'n':
            print("You chose not to add more data.")
            break
        else: 
            print("You have reached the maximum attempts allowed")
            print("The prrogram will move on to graphing")
            break
    return
def age_hl_dict(age, age_unit, measure, measure_unit,age_length_cm,age_length_inch,age_height_cm,age_height_inch):
    """ Create and return four dictionaries for length/height data."""
    
    
    
    if age_unit == 'm':  # measured in months → length
        if measure_unit == 'cm':
            age_length_cm[age] = measure
            length_inch = measure / 2.54
            age_length_inch[age] = length_inch
        else:  # assume 'inch'
            age_length_inch[age] = measure
            length_cm = measure * 2.54
            age_length_cm[age] = length_cm
    else:  # age in 'y' with height
        if measure_unit == 'cm':   
            age_height_cm[age] = measure
            height_inch = measure / 2.54
            age_height_inch[age] = height_inch
        else:  # assume 'inch'
            age_height_inch[age] = measure
            height_cm = measure * 2.54
            age_height_cm[age] = height_cm

    return age_length_cm, age_length_inch, age_height_cm, age_height_inch

def age_weight_dict(age, age_unit, weight, weight_unit,age_m_weight_kg,
                    age_m_weight_lb,
                    age_y_weight_kg,age_y_weight_lb):
    """ Create and return four dictionaries for weight data."""    
    weight_kg=0
    weight_lb=0
    if age_unit == 'm':
        if weight_unit == 'kg':
            age_m_weight_kg[age]= weight
            weight_lb = weight * 2.2
            age_m_weight_lb[age]= weight_lb
        else:
            age_m_weight_lb[age]= weight
            weight_kg = weight / 2.2
            age_m_weight_kg[age]= weight_kg
    else:
        if weight_unit == 'kg':
            age_y_weight_kg[age]= weight
            weight_lb = weight * 2.2
            age_y_weight_lb[age]= weight_lb
        else:
            age_y_weight_lb[age]= weight
            weight_kg = weight / 2.2
            age_y_weight_kg[age]= weight_kg

    return age_m_weight_kg, age_m_weight_lb, age_y_weight_kg, age_y_weight_lb

def create_dict(child_data):
    """initalize dictionaries to accumulate data in using the for loop"""
    age_length_cm    = {}
    age_length_inch  = {}
    age_height_cm    = {}
    age_height_inch  = {}
    age_m_weight_kg    = {}
    age_m_weight_lb    = {}
    age_y_weight_kg={}
    age_y_weight_lb={}

    # make sure reader is at the beginning of the file
    child_data.seek(0)

    # skip the name line
    next(child_data)

    # use second line as header for columns
    dict_reader = csv.DictReader(child_data, delimiter='|')

    # now each header is a key for dictionary
    # iterate through each row
    for row in dict_reader:
        age = float(row['Age'])
        age_unit = row['Age unit']
        measure = float(row['Height or lengt'])
        measure_unit = row['Measure unit']
        weight = float(row['Weight'])
        weight_unit = row['Weight unit']

        age_length_cm, age_length_inch, age_height_cm, age_height_inch = age_hl_dict(age, age_unit, measure, measure_unit,age_length_cm,age_length_inch,age_height_cm,age_height_inch)
        age_m_weight_kg, age_m_weight_lb, age_y_weight_kg, age_y_weight_lb = age_weight_dict(age, age_unit, weight, weight_unit,age_m_weight_kg, age_m_weight_lb, age_y_weight_kg, age_y_weight_lb)

    return age_length_cm, age_length_inch, age_height_cm, age_height_inch, age_m_weight_kg, age_m_weight_lb, age_y_weight_kg, age_y_weight_lb



def decide_labels(
    age_length_cm, age_length_inch,
    age_height_cm, age_height_inch,
    age_m_weight_kg, age_m_weight_lb,
    age_y_weight_kg, age_y_weight_lb
):
    """
    Prompt the user to pick one of eight growth‐tracking datasets.
    Returns the chosen mapping (age→measurement) or None on invalid choice.
    """
    target_list = None
    menu = {
        1: (age_length_cm,   "Age (months)", "Length (cm)",   "Age vs Length"),
        2: (age_length_inch, "Age (months)", "Length (inch)", "Age vs Length"),
        3: (age_height_cm,   "Age (years)",  "Height (cm)",   "Age vs Height"),
        4: (age_height_inch, "Age (years)",  "Height (inch)", "Age vs Height"),
        5: (age_m_weight_kg, "Age (months)", "Weight (kg)",   "Age vs Weight"),
        6: (age_m_weight_lb, "Age (months)", "Weight (lb)",   "Age vs Weight"),
        7: (age_y_weight_kg, "Age (years)",  "Weight (kg)",   "Age vs Weight"),
        8: (age_y_weight_lb, "Age (years)",  "Weight (lb)",   "Age vs Weight"),
    }

    print("Please choose one of the following:")
    for key, (target_list, xlabel, ylabel, title) in menu.items():
        print(f"  {key}: {title}  [{xlabel} vs {ylabel}]")

    try:
        choice = int(input("Enter choice number: "))
        target_list, xlabel, ylabel, title = menu[choice]
    except (ValueError, KeyError):
        print("Invalid choice; please enter a number from 1 to 8.")
        return None

    # configure the plot labels and title
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.title(title)

    return target_list


def graph_data(
    age_length_cm, age_length_inch,
    age_height_cm, age_height_inch,
    age_m_weight_kg, age_m_weight_lb,
    age_y_weight_kg, age_y_weight_lb, target_list
):
    """
    Repeatedly call decide_labels until a valid dataset is chosen,
    then plot age vs. measurement.
    """
    attempts = 0

    while target_list is None and attempts < 3:
        
        print("No data available in this category. Please pick again.")
        target_list = decide_labels( 
            age_length_cm, age_length_inch,
            age_height_cm, age_height_inch,
            age_m_weight_kg, age_m_weight_lb,
            age_y_weight_kg, age_y_weight_lb
        )
        attempts += 1

    if attempts>=3:
        print("You have reached the maximum attempts. Exiting…")
        return

    # Extract ages and measures, optionally sort by age
    ages = []
    measures = []
    
    print("The target dictionary :", target_list)
    print(type(target_list)) # Debugging line to check the type of target_list
    
    for age, measure in target_list.items():
        ages.append(age)
        measures.append(measure)
    ages= sorted(ages)
    measures= sorted(measures)
    print("The ages list:", ages)
    print("The measures list:", measures)
    plt.plot(ages, measures, marker='o', linestyle='-', color='black')
    plt.show()

def main():
    """ The main function to run the program"""
    # This program uses matplotlib for graphing, which won't display in OnlineGDB.
    # To see full functionality, please run locally or use a platform that supports graphical output.

    # Global declarations
    weight_unit_allowed = {
    "lb": "lb", "lbs": "lb", "pound": "lb", "pounds": "lb",
    "kg": "kg", "kgs": "kg", "k": "kg", "kilo": "kg"
    }
    age_unit_allowed = {
    'months': 'm', 'm': 'm', 'month': 'm',
    'y': 'y', 'year': 'y', 'yr': 'y', 'years': 'y'
    }
    measure_unit_allowed = {
    'cm': 'cm', 'centimeter': 'cm', 'centimeters': 'cm', 'c': 'cm',
    'inch': 'inch', 'inches': 'inch', 'in': 'inch', 'i': 'inch'
    }
    answer_allowed = {
    'y': 'y', 'Y': 'y', 'yes': 'y', 'Yes': 'y', 'ye': 'y',
    'n': 'n', 'N': 'n', 'no': 'n', 'No': 'n'
    }
    name=''
    
    
    
    print("This program will get the child's data and create growth graphs")
    child_name=input("What is the child's name? ")
    name= cleanup(child_name.strip())
    filename=name+".csv"
    print("The file name is:", filename)
    #Check if the file already exists
    available=check_file(filename)
    
    #if it is a new file, write the header block

    if not available:
        with open(filename, "a+", encoding='utf-8') as child_data:
            child_data.write(f" Name of the child: {name}\n")
            header_fields=["Date/time", "Age", "Age unit","Height or lengt", "Measure unit", "Weight", "Weight unit"]
            child_data.write("|".join(header_fields)+"\n")
    #open file for appending. The header should exist already.
    child_data=open(filename, "a+", encoding='utf-8')
    #collect data if wanted
    
    
    obtain_data(name, child_data, answer_allowed, age_unit_allowed, measure_unit_allowed, weight_unit_allowed)
        
    #read back csv and unpack to individual lists
    age_length_cm, age_length_inch, age_height_cm, age_height_inch,age_m_weight_kg, age_m_weight_lb, age_y_weight_kg, age_y_weight_lb =create_dict(child_data)
    #generate the graphs as long as needed. 
    continue_graphing='y'
    attempts=0
    max_attempts=3
    while True:
        
        if continue_graphing=='y':
            #decide which metrics to graph
            target_list=decide_labels (age_length_cm,
            age_length_inch,
            age_height_cm,
            age_height_inch,
            age_m_weight_kg,
            age_m_weight_lb,
            age_y_weight_kg,
            age_y_weight_lb )  
            graph_data(age_length_cm, age_length_inch,
            age_height_cm, age_height_inch,
            age_m_weight_kg, age_m_weight_lb,
            age_y_weight_kg, age_y_weight_lb,target_list)
            continue_graphing=input("Do you want to graph another metric? (y/n) ").strip().lower()
            continue_graphing=answer_allowed.get(continue_graphing)
            continue
        elif continue_graphing is None and attempts < max_attempts-1:
            attempts += 1
            print("You entered an invalid response.")
            print("Please enter y or n")
            continue_graphing=input("Do you want to graph another metric? (y/n) ").strip().lower()
            continue_graphing=answer_allowed.get(continue_graphing)    
            continue
        #ending the program
        elif continue_graphing=='n':
            print("The program is ending now…")
            child_data.close()
            sys.exit()
        else:
            print("You have reached the maximum attempts. The program is ending now…")
            child_data.close()
            sys.exit()
if __name__=="__main__":
    main()
