import json

# ========== Contact Book ==========

# 1. Add Contact
# 2. View All Contacts
# 3. Search Contact
# 4. Update Contact
# 5. Delete Contact
# 6. Exit

# Select an option:


Contact = {}
try:  
     with open("contact.json", "r") as file:
        Contact = json.load(file)
         
except FileNotFoundError:
    Contact = {}


# Function to add contact
def Add_Contact():

    print("""========================================
        Selected Add Contact
========================================
""")
    Name = str(input("Enter name:")).upper()
    Number = str(input("Enter Number:"))


    if Name in Contact:
        print("Contact Already Existed")

    else:
        Contact[Name] = {
                    "name" : Name,
                    "number": Number
        }

        # Save all contacts to file
        with open("contact.json", "w") as file:
            json.dump(Contact, file, indent=4)

        print("✅ Contact Added Successfully!")
        print("-"*30)
        print("")

                                            
def View_Contacts():

    print("""========================================
        Selected View all Contact
========================================
""")
    if not Contact:
        print("NO Contact Found!")

    else:
        for i in Contact:
            print(f"Name   : {Contact[i]['name']}")
            print(f"Number : {Contact[i]['number']}")
            print("-" * 30)
        print("")
                                                
def Search_Contact():
    print("""========================================
        Selected Search Contact
========================================
""")

    if not Contact:
        print("NO Contact Found!")

    else:
        Name = input("Enter name to search:").upper()
        if Name in Contact:
            print("---------------Contact Found------------------")
            print("Name =", Contact[Name]["name"])
            print("Number =", Contact[Name]["number"])
            print("----------------------------------------------")
            print("")

        else:
            print("No Contact found")


def Update_Contact():
    print("""========================================
        Selected Update Contact
========================================
""")
    Name = input("Enter name to search:").upper()
    
    if not Contact:
        print("NO Contact Found!")
    
    elif Name in Contact:
        print("----------------Contact Found-----------------")
        print("Name =", Contact[Name]["name"])
        print("Number =", Contact[Name]["number"])

        print("Want to Update name: Select 1")
        print("Want to update number: Select 2")
        
        choice = int(input("Enter your Choice:"))
        if choice == 1:
            new_name = input("Enter New Name:").upper()
            Contact[new_name] = Contact.pop(Name)
            Contact[new_name]["name"] = new_name
            with open("contact.json","w") as file:
                json.dump(Contact, file, indent=4)

            print("Name Updated Successfuly")
            print("-"*30)
            print("")
        
        elif choice == 2:
            new_number = str(input("Enter New Number:"))
            Contact[Name]["number"] = new_number
            with open("contact.json","w") as file:
                json.dump(Contact, file, indent=4)

            print("Number Updated Successfully")
            print("-"*30)
            print("")
        
           
    else:
        print("Contact Not Found!")


def Delete_Contact():
    print("""========================================
        Selected Delete Contact
========================================
""")                      
    print("Search Contact to Delete")
    if not Contact:
            print("NO Contact Found!")
    
    else:
        Name = input("Enter name to search:").upper()
        if Name in Contact:
            print("----------------Contact Found-------------")
            print("Name =", Contact[Name]["name"])
            print("Number =", Contact[Name]["number"])

            deleting = input("Are you sure to delete this Contact y/n:")

            if deleting.lower() == "y":
                del Contact[Name]    
                with open("contact.json", "w") as file:
                    json.dump(Contact, file, indent=4)

                print("Contact Deleted Successfully")
                print("-"*30)
                print("")


            else:
                print("Contact not deleted")
    
        else:
            print("No Contact found")



while True:
    print("""=================================================================
                        MAIN MENU                                    
=================================================================""")

    print('''1. Add Contact
2. View All Contacts
3. Search Contact
4. Update Contact
5. Delete Contact
6. Exit''')
    
    try:
        option = int(input("Enter your choice:"))
    
    except ValueError:
        print("Invalid input, Please Enter Valid Input")
        continue

    if option == 1:
        Add_Contact()

    elif option == 2:
        View_Contacts()

    elif option == 3:
        Search_Contact()

    elif option == 4:
        Update_Contact()

    elif option == 5:
        Delete_Contact()

    elif option == 6:
        print("Program Ended Successdully!!")
        break

    else:
        print("Please choose between 1 and 6.")

   