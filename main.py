#contact system management

import json

def add_person():
    name = input("Name: ")
    age = input("age: ")
    email = input("email: ")

    person = {"name": name, "age": age, "email": email}
    return person

def display_people(people):
    if not people:                       
        print("No contacts found.")      
        return
    for i, person in enumerate (people):
        print(f"{i+1} - {person['name']} | {person['age']} | {person['email']}")

def delete_contact(people):
    if not people:                       
        print("No contacts to delete.")  
        return 
    display_people(people)
    while True:
        number = input("enter a number to delete: ")
        try:
            number = int(number)
            if number <= 0 or number > len(people):
                print("Invalid number, out of range")
            else:
                break
        except:
            print("Invalid number")
    people.pop(number-1)
    print("person deleted")

def search(people):
    search_name = input("search for a name: ").lower()
    results=[]
    for person in people:
        name =person["name"]
        if search_name in name.lower():
            results.append(person)
    display_people(results)
            
print("Hi, welcome to the contact managemnt system.")
print()

try:                                                     
    with open("contacts.json", "r") as f:                
        people = json.load(f)["contacts"]                
except (FileNotFoundError, json.JSONDecodeError):        
    people = [] 

while True:
    print()
    print("contact list size:", len(people))
    command = input("you can 'add', 'view', 'delete', 'search' and 'Q' for quit: " ).lower()
    if command == "add":
        person = add_person()
        people.append(person)
        print("person added")
    elif command == "view":
        display_people(people)    
    elif command == "delete":
        delete_contact(people)
    elif command == "search":
        search(people)
    elif command == "q":
        break
    else:
        print("Invalid command")

with open("contacts.json", "w") as f:
    json.dump({"contacts": people}, f, indent=4)




                
