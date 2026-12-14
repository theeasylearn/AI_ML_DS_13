class Student:
    def __init__(self, roll_no, name):
        self.roll_no = roll_no
        self.name = name
        self.left = None
        self.right = None
        self.height = 1
# Return the height of a node
def get_height(node):
    if node is None:
        return 0
    return node.height
# Calculate the balance factor
def get_balance(node):
    if node is None:
        return 0
    return get_height(node.left) - get_height(node.right)
# Update the height of a node
def update_height(node):
    node.height = 1 + max(get_height(node.left),
                          get_height(node.right))
# Perform right rotation
def rotate_right(root):
    new_root = root.left
    root.left = new_root.right
    new_root.right = root
    update_height(root)
    update_height(new_root)
    return new_root
# Perform left rotation
def rotate_left(root):
    new_root = root.right
    root.right = new_root.left
    new_root.left = root
    update_height(root)
    update_height(new_root)
    return new_root
# Insert a new student
def insert(root, roll_no, name):
    if root is None:
        return Student(roll_no, name)
    # Perform normal BST insertion
    if roll_no < root.roll_no:
        root.left = insert(root.left, roll_no, name)
    elif roll_no > root.roll_no:
        root.right = insert(root.right, roll_no, name)
    else:
        # Duplicate roll numbers are not allowed
        return root
    # Update height and check balance
    update_height(root)
    balance = get_balance(root)
    # Left-Left case
    if balance > 1 and roll_no < root.left.roll_no:
        return rotate_right(root)
    # Left-Right case
    if balance > 1 and roll_no > root.left.roll_no:
        root.left = rotate_left(root.left)
        return rotate_right(root)
    # Right-Right case
    if balance < -1 and roll_no > root.right.roll_no:
        return rotate_left(root)
    # Right-Left case
    if balance < -1 and roll_no < root.right.roll_no:
        root.right = rotate_right(root.right)
        return rotate_left(root)
    return root
# Search for a student using roll number
def search(root, roll_no):
    if root is None:
        return None
    if roll_no == root.roll_no:
        return root
    if roll_no < root.roll_no:
        return search(root.left, roll_no)
    return search(root.right, roll_no)
# Delete a student using roll number
def delete(root, roll_no):
    if root is None:
        return None
    # Find the student to remove
    if roll_no < root.roll_no:
        root.left = delete(root.left, roll_no)
    elif roll_no > root.roll_no:
        root.right = delete(root.right, roll_no)
    else:
        # Zero or one child
        if root.left is None:
            return root.right
        if root.right is None:
            return root.left
        # Find smallest node in right subtree
        successor = root.right
        while successor.left is not None:
            successor = successor.left
        # Copy the replacement record
        root.roll_no = successor.roll_no
        root.name = successor.name
        root.right = delete(root.right, successor.roll_no)
    # Update height after deletion
    update_height(root)
    balance = get_balance(root)
    # Left-Left case
    if balance > 1 and get_balance(root.left) >= 0:
        return rotate_right(root)
    # Left-Right case
    if balance > 1 and get_balance(root.left) < 0:
        root.left = rotate_left(root.left)
        return rotate_right(root)
    # Right-Right case
    if balance < -1 and get_balance(root.right) <= 0:
        return rotate_left(root)
    # Right-Left case
    if balance < -1 and get_balance(root.right) > 0:
        root.right = rotate_right(root.right)
        return rotate_left(root)
    return root
# Display all students using inorder traversal
def display(root):
    if root is not None:
        display(root.left)
        print(root.roll_no, root.name)
        display(root.right)
# Main program
root = None
while True:
    print("\n----- Student Management System -----")
    print("1. Insert Student")
    print("2. Search Student")
    print("3. Delete Student")
    print("4. Display All Students")
    print("5. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        roll_no = int(input("Enter roll number: "))
        student = search(root, roll_no)
        if student is not None:
            print("Roll number already exists")
        else:
            name = input("Enter student name: ")
            root = insert(root, roll_no, name)
            print("Student inserted successfully")
    elif choice == "2":
        roll_no = int(input("Enter roll number to search: "))
        student = search(root, roll_no)
        if student is not None:
            print("Student found")
            print("Roll Number:", student.roll_no)
            print("Name:", student.name)
        else:
            print("Student not found")
    elif choice == "3":
        roll_no = int(input("Enter roll number to delete: "))
        student = search(root, roll_no)
        if student is not None:
            root = delete(root, roll_no)
            print("Student deleted successfully")
        else:
            print("Student not found")
    elif choice == "4":
        if root is None:
            print("No student records available")
        else:
            print("\nRoll No. Name")
            print("--------------------")
            display(root)
    elif choice == "5":
        print("Thank you")
        break
    else:
        print("Invalid choice. Please try again.")
    