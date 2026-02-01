import json


def menu():
    print("========menu========")
    print("1.add Contact person")
    print("2. show Contacts")
    print("0. Exit")
def add_person(name, phone_nun):
    try:
        with open("contacts.json","r") as contacts:
            jcontacts = json.load(contacts)
        print(type(jcontacts))
        jcontacts.append({"name":name,"phone_num":phone_nun})
        with open("contacts.json","w") as contacts1:
            json.dump(jcontacts , contacts1, indent=2)
    except Exception as e:
        print(f"Error: {e}")

def show():
    try:
        with open("contacts.json","r") as contacts:
            jcontacts = json.load(contacts)
        for contact in jcontacts:
            print(f"name: {contact["name"]}")
            print(f"phone number: {contact["phone_num"]}")


    except Exception as e:
        print(f"Error: {e}")

