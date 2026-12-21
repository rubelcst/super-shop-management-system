#import function and Variable
from products import students_dic,DEFAULT_MESSAGE,find_student,get_student_identity
from add_product import add_student
from delete_product import delete_student
from product_catagory import show_departments
from report import generate_report
from search_product import search_student
from show_product import display_students
from update_product import update_marks

# MAIN FUNCTION: Menu-driven program
def main():
    while True:
        print("\n" + "=" * 35)
        print("   SHOP MANAGEMENT SYSTEM")
        print("=" * 35)
        print("1. Add Product")
        print("2. Search Product")
        print("3. Update Price")
        print("4. Delete Product")
        print("5. Display All Products")
        print("6. Show Catagory")
        print("7. Generate Report")
        print("0. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            search_student()
        elif choice == "3":
            update_marks()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            display_students()
        elif choice == "6":
            show_departments()
        elif choice == "7":
            generate_report()
        elif choice == "0":
            print("Thank you for using the system!")
            break
        else:
            print("Invalid option. Please try again.")


# Start the program
if __name__ == "__main__":
    main()