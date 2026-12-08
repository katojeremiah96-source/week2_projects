tasks=[]
def show_menu():
    print("1. Add a task")
    print("2. View tasks")
    print("3. Remove a task")
    print("4.Quit")
while True:
    show_menu() 
    choice=input("Enter your choice:")
    if choice=="1":
        task=input("what is your task:")
        tasks.append(task)
        print(tasks)
    elif choice=="2":
        for index,task in enumerate(tasks, start=1):
            print(f"{index}.{task}")
    elif choice=="3":
        task=input("enter the task to remove:")
        tasks.remove(task)
        print(tasks)
    elif choice=="4":
         break




          

    
   


       

    
    
