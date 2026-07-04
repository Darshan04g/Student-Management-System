"""Student Managment System"""

student = []        #empty list for student

def addstudent():
    name = str(input("\nEnter Student Name: "))
    num = int(input("Enter Student Roll-No: "))
    student.append((name,num))

def viewstudent():
    print("\nList of Student:")
    print("="*30)
    print("Roll-no\t\t Name")
    print("="*30)
    if not student:
        print("List was empty!")
    else:
        for i in student:
            print(i[1],"\t\t",i[0])
        print("="*30,"\n")

def searchstudent():
    if not student:
        print("List was empty!")
    else:
        find = int(input("Enter Student Roll-No:"))
        flag = False
        for i in student:
            if find == i[1]:
                print("Find Succsesfully.")
                print("name : ",i[0]," ","Roll-no : ",i[1])
                flag = True
                break
        if flag == False:
            print("Studnet not founded.")

def deletestudent():
    if not student:
        print("List was empty!")
    else:
        find = int(input("Enter Student Roll-No:"))
        for i in student:
            if find == i[1]:
                print("name : ",i[0]," ","Roll-no : ",i[1])            
                student.remove(i)
                print("Student removed.")

def countstudent():
    lenth = len(student)
    print("Total Student in list : ",lenth)

#Creating menu for the student management system

while True:
    print("="*35,)
    print("     Student Managment System")
    print("="*35)

    print("\n1. Add Student\n2. View Student\n3. Search Studnet\n4. Delete Student\n5. Count Student\n6. Exit")
    print("="*35)

    choice = int(input("Enter Your Choice : "))
    match choice:
        case 1:
           addstudent()
        case 2:
            viewstudent()
        case 3:
            searchstudent()
        case 4:
            deletestudent()
        case 5:
            countstudent()
        case 6:
            print("Thank you for using us.")
            print("Exiting........")
            break
        case _:
            print("Invalid choice please try again!!!!")