# List creation with text
my_list = ["apple", "banana", "cherry"] 
#List creation with numbers
my_list2 = [1, 2, 3, 4, 5]

#Print first and last element of the list
print("First element of my_list:", my_list[0])
print("Last element of my_list:", my_list[-1])

#Add an item to the list
my_list.append("orange")

#Add an item at a specific index
my_list.insert(1, "kiwi")

print("Updated my_list:", my_list)

#Extracting a sublist from the list
print("Sublist from index 1 to 3:", my_list[1:-1])

#Count number of items in the list
print("Number of items in my_list:", len(my_list))

#Remove an item from the list
my_list.remove("banana")

#Remove last item from the list
my_list.pop()

#Test List membership
if "apple" in my_list:
    print("Apple is in the list")

#List Concatenation
combined_list = my_list + my_list2

#List Comprehension
squared_numbers = [x**2 for x in my_list2]
print("Squared numbers:", squared_numbers)

# Set creation with numbers
my_set = {1, 2, 3, 4, 5}

#Adding an item to the set
my_set.add(6)

#Removing an item from the set
my_set.remove(3)

#Check membership in the set
if 4 in my_set: 
    print("4 is in the set")

#Set operations
union_set = my_set.union({7, 8, 9})
intersection_set = my_set.intersection({4, 5, 6})

#Printing the results of set operations
print("Union of sets:", union_set)
print("Intersection of sets:", intersection_set)

#Tuples with numbers
my_tuple = (1, 2, 3, 4, 5)
#Accessing elements in the tuple
print("First element of my_tuple:", my_tuple[0])
#Tuples can be unpacked into variables
a, b, c = my_tuple[:3]
print("Unpacked values:", a, b, c)
#Tuples with mixed data types
mixed_tuple = (1, "Hello", 3.14, True)
print("Mixed tuple:", mixed_tuple)
#Nested tuples
nested_tuple = (1, (2, 3), (4, 5, 6))
print("Nested tuple:", nested_tuple)
#Accessing elements in nested tuples
print("Second element of nested_tuple:", nested_tuple[1])


#Dictionaries with key-value pairs
employee_data = {
    "name": "John Doe",
    "age": 30,
    "department": "HR",
    "skills": ["communication", "recruitment", "training"]
}

#Accessing values in the dictionary
print("Employee Name:", employee_data["name"])

#Using GET method to access values
print("Employee Age:", employee_data.get("age"))

#Adding a new key-value pair to the dictionary
employee_data["location"] = "New York"

#Removing a key-value pair from the dictionary
del employee_data["department"]

#Iterating through the dictionary
for key, value in employee_data.items():
    print(f"{key}: {value}")