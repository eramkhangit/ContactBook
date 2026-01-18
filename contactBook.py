"""
CLI contact book (csv-powered)

Create a terminal base contact book tools that stores and manage contacts using csv files.

Your program should :
1. Ask the user to choose one of the following options:
- add a new contact
- view all contact 
- search the contact by name 
- exit
2. Store contacts in a file called contacts.csv with columns
- Name 
- Phone
- Email
3. If the file is not exist it creates automatically.
4. Keep the interface clean and clear.

More :
- Format the contact list in table like view
- Allow partial match search
- Prevent duplicate names from being added.
"""
import csv
import os

FILE_NAME = 'contacts.csv'

if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, 'w', newline="", encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["Name", "Phone", "Email"]) # If i created file manually then row never creates and in this case it'll create problem 


def add_contacts():

    name = input("Name :").strip().capitalize()
    phone = input("Phone :").strip()
    email = input("Email :").strip()

    # check duplicate contact in csv 
    with open(FILE_NAME, 'r', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        # print("FIELDNAMES:", reader.fieldnames)
 
        for row in reader :
           if row["Name"].lower() == name.lower():
               print("Contact name is already exist!")
               return 
           
    # add contact to csv file
    with open(FILE_NAME, 'a', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow([name, phone, email])
        print(f"\nContact added!")    

def view_contacts():
    with open(FILE_NAME, 'r', encoding='utf-8') as csvfile:
        reader = csv.reader(csvfile)
        rows = list(reader)
        if len(rows) < 1:
          print(f'\n no contact found!\n')
          return
      
        for row in rows[1:]:
            # if len(row) != 3:
            #   print("⚠️ Skipping invalid row:", row)
            #   continue
            print(f'{row[0]} | {row[1]} | {row[2]}')
        print()

def search_contact():
    term = input("Enter the name to search : ").strip().lower()
    found = False

    with open(FILE_NAME, 'r', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            if term in row["Name"]:
                print(f'{row["Name"]} | {row["Phone"]}')
                found = True

    if not found:
        print(f'No contact found!')            

def main():
    while True:
        print(f'\n___ Contact Book ______') 
        print("1- add a new contact")
        print(f'2- view all contact') 
        print(f'3- search the contact by name') 
        print(f'4- exit')

        choice = input("Enter your choice (1-4) ").strip()

        match choice:
            case "1":
                add_contacts()
            case "2":
                view_contacts()
            case "3":
                search_contact()
            case "4":
                print("Thanks for using our software")
                break
            case _:
                print("Invalid choice number (1-4) !")    

if __name__ == "__main__":
  main()                        