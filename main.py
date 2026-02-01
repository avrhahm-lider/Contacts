import json
import datetime

def menu():
    print("========menu========")
    print("1. Add Contact person")
    print("2. Show Contacts")
    print("3. Search a Contact person ")
    print("4. Delete a Contact person ")
    print("5. Editing a Contact person ")
    print("6. Backup")
    print("0. Exit")
    print("====================")
def add_person(name, phone_nun,email):
    try:
        with open("contacts.json","r") as contacts:
            jcontacts = json.load(contacts)
        for cont in jcontacts:
            if cont["name"] == name:
                print("Contact already exists.")
                return
        print(type(jcontacts))
        jcontacts.append({"name":name,"phone_num":phone_nun,"email":email})
        with open("contacts.json","w") as contacts1:
            json.dump(jcontacts , contacts1, indent=2)
    except Exception as e:
        print(f"Error: {e}")

def show():
    try:
        with open("contacts.json","r") as contacts:
            jcontacts = json.load(contacts)
        jcontacts.sort(key = (lambda x: x ["name"]))
        print()
        print("********contacts*********")
        for contact in jcontacts:
            print(f"name: {contact["name"]}")
            print(f"phone number: {contact["phone_num"]}")
            if contact["email"]:
                print(f"email: {contact["email"]}")
            else:
                print(f"email: no email")
            print("************************")
    except Exception as e:
        print(f"Error: {e}")
def search(name):
    try:
        with open("contacts.json","r") as contacts:
            jcontacts = json.load(contacts)
        for contact in jcontacts:
            if name == contact["name"]:
                print("********contact*********")
                print(f"name: {contact["name"]}")
                print(f"phone number: {contact["phone_num"]}")
                print(f"email: {contact["email"]}")
                print("************************")
                return
        print("contact person not found")
        return

    except Exception as e:
        print(f"Error: {e}")
def delete(name):
    try:
        with open("contacts.json","r") as contacts:
            jcontacts = json.load(contacts)
        for i in range(len(jcontacts)):
            if name == jcontacts[i]["name"]:
                print("********deleted*********")
                print(f"name: {jcontacts[i]["name"]}")
                print(f"phone number: {jcontacts[i]["phone_num"]}")
                print(f"email: {jcontacts[i]["email"]}")
                print("************************")
                jcontacts.pop(i)
                with open("contacts.json","w") as contacts1:
                    json.dump(jcontacts,contacts1)
                return
        print("contact person not found")
        return
    except Exception as e:
        print(f"Error: {e}")
def edit(name):
    try:
        with open("contacts.json","r") as contacts:
            jcontacts = json.load(contacts)
        for i in range(len(jcontacts)):
            if name == jcontacts[i]["name"]:
                new_num = input("enter the new number")
                jcontacts[i]["phone_num"] = new_num
                print("********edited*********")
                print(f"name: {jcontacts[i]["name"]}")
                print(f"phone number: {jcontacts[i]["phone_num"]}")
                print(f"email: {jcontacts[i]["email"]}")
                print("************************")
                with open("contacts.json","w") as contacts1:
                    json.dump(jcontacts,contacts1)
                return
        print("contact person not found")
        return
    except Exception as e:
        print(f"Error: {e}")
def backup():
    try:
        with open("contacts.json","r") as contacts:
            jcontacts = json.load(contacts)
        date = str(datetime.date.today())
        new_file = date + ".json"
        with open(new_file,"w") as file:
            json.dump(jcontacts,file,indent=2)
    except Exception as e:
        print(f"Error: {e}")
def format():
    with open("contacts.json","r") as cont:
        contacts = json.load(cont)
    with open("format.csv","w") as file:
        file.write("name,phone number,email \n")
        for contact in contacts:
            name = contact["name"]
            num = contact["phone_num"]
            email = contact["email"]
            file.write(f"{name},{num},{email}\n")

def choices(choice):
    if choice == 1:
        name = input("enter the name: ")
        num = input("enter the phone number: ")
        email = input("enter the email")
        add_person(name, num, email)
    elif choice == 2:
        show()
    elif choice == 3:
        name = input("enter the name")
        search(name)
    elif choice == 4:
        name = input("enter the name")
        delete(name)
    elif choice == 5:
        name = input("enter the name")
        edit(name)
    elif choice == 6:
        backup()
    else:
        print("invalid number")
format()
if   not __name__ == "__main__":
    while True:
        menu()
        try:
            choice = int(input("enter: "))
        except ValueError:
            print("invalid choice please try agen")
            continue
        except Exception as e:
            print(f"Error: {e} please try agen")
            continue
        if choice == 0:
            break
        else:
            choices(choice)



