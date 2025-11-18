from model import Model
from view import View
from controller import Controller

if __name__ == '__main__':
    # Create the model, view, and controller
    data_model = Model()
    viewer = View()
    control = Controller(data_model, viewer)  # Pass the model and view

    # Main menu
    while True:
        print("\n=== Phone Directory ===")
        print("1. Show all contacts")
        print("2. Search by family name")
        print("3. Add new contact")
        print("4. viewtk")
        print("5 EXit")

        choice = input("Choose an option (1-5): ")

        if choice == '1':
            control.show_all()
        elif choice == '2':
            control.search()
        elif choice == '3':
            n = int(input("the nmbr of persons you want "))
            for i in range(n):
                control.add()
            control.add()

        elif choice == '5':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")