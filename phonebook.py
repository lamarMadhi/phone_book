phone_book = {"1111111111":"lamar",
              "2222222222":"saleh",
              "3333333333":"norah",
              "4444444444":"yeslam"}
def is_valid_number (number) :
    count =0
    for char in number :
        count += 1
    if count !=10:
        return False
    for char in number :
        if char <"0" or char >  "9" :
            return False
        return True
def find_name_by_number ():
    phone_number = input("Enter the phone number: ")
    if not is_valid_number(phone_number):
         print("this is invalid number")
    else:
            if phone_number in phone_book :
                print(phone_book[phone_number])
            else:
               print("sorry the number is not found")


def find_number_by_name():
    name = input("enter the name : ")
    for number , owner in phone_book.items():
        if owner == name:
            return
    print("sorry the name is not found")
def add_new_contact() :
    new_name = input("Add new name: ")
    new_number = input("Add new number: ")
    if is_valid_number(new_number):
        phone_book[new_number]= new_name
        print("contact added successfully! ")
    else:
        print("this is invalid number")

find_name_by_number()
find_number_by_name()
add_new_contact()
find_number_by_name()
find_name_by_number()
