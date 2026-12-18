contacts={}

def show_menu():
    print("1. Add a contact")
    print("2. View all contacts")
    print("3. Search for a contact")
    print("4. Delete a contact")
    print("5. Quit")
    
while True:
        
        show_menu()
        choice=input("Select a choice to perform:")
        if choice=="1":
            name=input("Enter your name:")
            telephone_number=input("Enter your phone number:")
            contacts[name]=telephone_number
            print("contact added")
        
        elif choice=="2":
          if not contacts:
                  print("No contacts yet")
          else:
            for name, telephone_number in contacts.items():
             print(f"{name}: {telephone_number}")

        elif choice=="3":
            name=input("Enter name to search:")
            search_contact=contacts.get(name,"not found")
            print(search_contact)

        elif choice=="4":
            delete_contact=input("Enter name to delete:")
            print(contacts.pop(delete_contact, "name not found"))
            print("Contact deleted")

        elif choice=="5":
         break    
             



  

 




