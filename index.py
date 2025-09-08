import pyfiglet
import json
import time
import sys
from datetime import datetime
import requests

def typewriter_print(text, delay=0.05):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

with open('config.json', 'r') as file:
    config = json.load(file)
birthdate_str = config.get('birthdate')
name = config.get('name')
birthdate = datetime.strptime(birthdate_str, '%Y-%m-%d')
today = datetime.now().date()
birthdate_date = birthdate.date()  # Get just the date part
age = today.year - birthdate_date.year - ((today.month, today.day) < (birthdate_date.month, birthdate_date.day))
this_year_birthday = birthdate_date.replace(year=today.year)
days_until_birthday = (this_year_birthday - today).days
if days_until_birthday < 0:
    days_until_birthday += 365

if days_until_birthday == 0:
    typewriter_print(pyfiglet.figlet_format("Happy Birthday!"), 0.0025)
    typewriter_print(pyfiglet.figlet_format("You are now " + str(age) + " years old!"), 0.0025)
    typewriter_print(pyfiglet.figlet_format("A random fact about your birth year is that " + requests.get(f"http://numbersapi.com/" + str(birthdate.year) + "/year").text), 0.0025)

if days_until_birthday != 0:
    message = pyfiglet.figlet_format("Hello, " + name + "\nYour birthday is in " + str(days_until_birthday) + " days")
    typewriter_print(message, 0.0025)
    print("What would you like to do?")
    time.sleep(0.5)
    typewriter_print("1. Check how old you will be")
    typewriter_print("2. Get a list of facts that happened on your birthday")
    typewriter_print("3. Get a fun math fact about your birthday date")
    typewriter_print("4. Change your birthday date")
    typewriter_print("5. Change your name")
    typewriter_print("6. Credits")
    typewriter_print("7. Exit")
    choice = input("Chose 1 to 7: ")
    if choice == '1':
        typewriter_print("You will be " + str(age + 1) + " years old on your next birthday")
    elif choice == '2':
        listOfFactsJsoned = requests.get("https://history.muffinlabs.com/date/" + str(birthdate.month) + "/" + str(birthdate.day))
        listOffFacts = listOfFactsJsoned.json()
        typewriter_print("List Of some events that happend on your birthday:")
        for event in listOffFacts['data']['Events'][:5]:
            typewriter_print(f"{event['year']}: {event['text']}", 0.01)
    elif choice == '3':
        math_fact = requests.get(f"http://numbersapi.com/" + str(birthdate.month) + "/" + str(birthdate.day) + "/date")
        typewriter_print("Fun geeks fact about your birthday date is that " + math_fact.text)
    elif choice == '4':
        new_date = input("Put here your new date in the format YYYY-MM-DD: ")
        try:
            new_birthdate = datetime.strptime(new_date, '%Y-%m-%d')
            config['birthdate'] = new_date
            with open('config.json', 'w') as file:
                json.dump(config, file, indent=4)
            typewriter_print("Your new birthday was updated to " + new_date)
        except ValueError:
            typewriter_print("Bad format, pleas do it in the format YYYY-MM-DD.")
    elif choice == '5':
        new_name = input("Put here your new name: ")
        config['name'] = new_name
        with open('config.json', 'w') as file:
            json.dump(config, file, indent=4)
        typewriter_print("Your new name was updated to " + new_name)
    elif choice == '6':
        typewriter_print("This program was made by @pkd2210 On github")
    elif choice == '7':
        typewriter_print("exiting")
        sys.exit()
    else:
        typewriter_print("Invalid number")