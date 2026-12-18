students={}
best_name=""
best_average=-1

def show_menu():
    print("1. Add a student")
    print("2. Add a score")
    print("3. View all students")
    print("4. Show top student")
    print("5.Quit")

def get_average(scores):
     if not scores:
          return 0
     else:
          return (sum(scores)/len(scores))
          
def get_grade(average):
     if average >=80:
          return "A"
     elif average >=70:
          return "B"
     elif average >=60:
          return "C"
     elif average >=50:
          return "D" 
     else:
           return "F"

while True:
      show_menu()
      choice=input("Select choice to perform:")

      if choice=="1":
            name=input("Enter name of student:")
            students[name]=[]
            print("Student added")

      elif choice=="2":
             name=input("Enter name of student:")
             if name in students:
                  score=int(input("What is the score of the student:"))
                  students[name].append(score)
                  print("students score added")
                
             else:
                  print("Student does not exist")
      elif choice=="3": 
           if not students:
                  print("No student!!")
           else:
             for name, scores in students.items():
                   avg=get_average(scores)
                   grade=get_grade(avg)
                   print(name,"Average:",avg,"Grade:",grade)                                                                                               

      elif choice=="4":
           if not students:
                print("No student")
           else:
                best_name=""
                best_average=-1
                for name, scores in students.items():
                     avg=get_average(scores)
                     if avg>best_average:
                          best_name=name
                          best_average=avg
                          print("Top student:",best_name,"Top_average:",best_average)
                          
      else: 
           if choice=="5":
                break
                   
           
           


        
               
             
          
     
                       
              
                  

                  





