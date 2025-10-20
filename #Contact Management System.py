#Contact Management System 
def norm(s: str) -> str:
    #strip + case-insensitive compare helper.
    return s.strip().casefold()

contacts = []
while True:

    menu = input("""Welcome to the Contact Mangement System
             Please select one of the options.
             1.Add a contact
             2.View all contacts
             3.Search for a contact
             4.Update a contact
             5.Detele a contact
             6.Exit 
Select: """)
    if menu == "1":
        name = input("Enter name: ").strip().title()
        age = input("Enter age: ").strip()
        sex = input("Enter gender: ").strip()
        idc = input("Enter ID: ").strip()
        new_contact = {"name": name,"age": age, "sex": sex, "idc": idc}
        contacts.append(new_contact)
        print(f"Your new contact: {name.title()}, {age} years old, {sex}, ID {idc}, has been add to the list")
        print()
    elif menu == "2":
        if contacts:
            print("These are all your contacts: ")
            for c in contacts:
                print(f"""Name:   {c['name']}
Age:    {c['age']}
Gender: {c['sex']}
ID:     {c['idc']}""")
                print()
        else:
            print("You don't have any contacts safe")
    elif menu == "3":
        Q = input("Enter the Name of the person you want to search: ")
        matches = [c for c in contacts if norm(c["name"]) == norm(Q)]
        if matches:
            print("Contact(s) found: \n")
            for c in matches:
                print(f"Name: {c['name']}")
                print(f"Age: {c['age']}")
                print(f"Gender: {c['sex']}")
                print(f"ID: {c['idc']}")
        else:
            Q2 = input(f"'{Q}' is not one of your contacts. Do you want to add '{Q}' as a new contact Y/N ? ").strip().lower()
            if Q2 == "y":
                name = input(f"Enter name [{Q}]: ").strip() or Q.title()
                age = input("Enter age: ").strip()
                sex = input("Enter gender: ").strip()
                idc = input("Enter ID: ").strip()
                new_contact = {"name": name,"age": age, "sex": sex, "idc": idc}
                contacts.append(new_contact)
                print(f"Your new contact: {name.title()}, {age} years old, {sex}, ID {idc}, has been add to the list")
            elif Q2 == "n":
                print(f"Okay '{Q}' was not added.")
            else:
                print("Please Select one valid option Y for yes and N for no.")
    elif menu == "4":
        Q = input("Enter the name of the contact you want to update: ")
        found = False
        for c in contacts:
            if norm(c["name"]) == norm(Q):
                print(f"""Current details: Name=    {c['name']}
Age=    {c['age']}
Gender= {c['sex']}
ID=     {c['idc']}""")
                new_name = input(f"Enter name: {c['name']}: ").title() or c["name"]
                new_age = input(f"Enter age: {c['age']}: ") or c["age"]
                new_sex = input(f"Enter genger: {c['sex']}: ") or c["sex"]
                new_idc = input(f"Enter ID: {c['idc']}: ") or c["idc"]
                # Update the dictionary of the contacts with the new information
                c["name"], c["age"], c["sex"], c["idc"] = new_name, new_age, new_sex, new_idc
                print(f"Contact '{new_name}' was updated seccefully!")
                found = True
                break
        if not found:
            print(f"No contact found with the name '{Q.strip().title()}'.")
    elif menu == "5":
        Q = input("Enter the name of the contact that you want to delete: ")
        for i, c in enumerate(contacts):
            if norm(c["name"]) == norm(Q): 
                Q2 = input(f"Are you sure you want to delete {c['name']} from your contacts: Y/N ? ").lower()
                if Q2 == "y":
                    contacts.pop(i)
                    print(f"{Q} as been remove from your contact list")
                elif Q2 == "n":
                    print(f"{Q} will be not remove from your contact list.")
                else:
                    print("Please select Y or N.")
    elif menu == "6":
        print("Good Bye !!")
        break

