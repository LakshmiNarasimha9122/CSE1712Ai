# Program to demonstrate list methods

my_list = [10, 20, 30, 40]

print("Original List:", my_list)

# Add an element using insert()
my_list.insert(2, 25)
print("After Add:", my_list)

# Append an element
my_list.append(50)
print("After Append:", my_list)

# Extend the list
my_list.extend([60, 70, 80])
print("After Extend:", my_list)

# Delete an element
del my_list[1]
print("After Delete:", my_list)