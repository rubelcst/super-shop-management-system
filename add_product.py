from products import students_dic,DEFAULT_MESSAGE,find_student,get_student_identity
# FUNCTION: Add a new student
def add_student():
    print("\n--- Add New Product ---")
    product_id = input("Enter Product ID: ").strip()

    if not product_id:
        print("Product ID cannot be empty.")
        return
    if find_student(product_id) is not None:
        print("This Student ID already exists!")
        return

    name = input("Enter Product Name: ").strip()
    department = input("Enter Product Catagory: ").strip()

    try:
        age = int(input("Enter Discount Price: "))
        marks = float(input("Enter Price : "))

        if age <= 0 or not 0 <= marks <= 100:
            print("Invalid price.")
            return

    except ValueError:
        print("Please enter valid numeric values.")
        return

    # DICTIONARY: Store one student's information
    student = {
        "id": product_id,
        "name": name,
        "age": age,
        "department": department,
        "marks": marks
    }

    # LIST: Add the dictionary to the list
    students_dic.append(student)

    print("Student added successfully!")
