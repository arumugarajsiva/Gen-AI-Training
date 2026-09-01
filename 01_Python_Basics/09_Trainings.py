from colorama import Fore, Style, init

#Initialize colorama
init(autoreset=True)

course_catalog = {
    "UI5" : {"trainer": "John Doe", "duration": "3 days", "hours": "20", "price": "$1000", "level": "Beginner"},
    "PYTHON" : {"trainer": "Jane Smith", "duration": "5 days", "hours": "40", "price": "$1500", "level": "Intermediate"},
    "JAVA" : {"trainer": "Mike Johnson", "duration": "4 days", "hours": "30", "price": "$1200", "level": "Advanced"},
    "ABAP" : {"trainer": "Emily Davis", "duration": "6 days", "hours": "50", "price": "$2000", "level": "Expert"},
    "RAP" : {"trainer": "David Wilson", "duration": "7 days", "hours": "60", "price": "$2500", "level": "Expert"},
    "CDS" : {"trainer": "Sarah Brown", "duration": "3 days", "hours": "20", "price": "$1000", "level": "Beginner"},
    "BTP" : {"trainer": "Chris Lee", "duration": "5 days", "hours": "40", "price": "$1500", "level": "Intermediate"}, 
    "CAPM" : {"trainer": "Anna White", "duration": "4 days", "hours": "30", "price": "$1200", "level": "Advanced"},
}

selected_course = []

print(Fore.CYAN + Style.BRIGHT + "Welcome to the Course Selection Portal!")

#Infinite loop to keep asking for course selection until the user decides to exit
while True:
    course_name = input("Enter the course name you want to select (or type 'exit' to finish): ").strip().upper()
    if course_name == 'EXIT':
        break
    elif course_name in course_catalog:
        selected_course.append(course_name)
        print(f"{course_name} has been added to your selection.")
    else:
        print(f"{course_name} is not available in the course catalog. Please try again.")

#Display the selected courses and their details with a total price at the end
print("\nYou have selected the following courses:")
total_price = 0 

for idx, course in enumerate(selected_course, start=1):
    details = course_catalog[course]
    print(f"{idx}. {course} - Trainer: {details['trainer']}, Duration: {details['duration']}, Hours: {details['hours']}, Price: {details['price']}, Level: {details['level']}")
    total_price += int(details['price'].strip('$'))

print(f"\nTotal Price for selected courses: ${total_price}")