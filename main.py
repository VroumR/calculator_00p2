from shape_manager import ShapeManager
from square import Square
from rectangle import Rectangle
from circle import Circle
from triangle import Triangle
from hexagon import Hexagon

#GITHUB https://github.com/VroumR/calculator_00p2.git

manager = ShapeManager()


def get_number(message):
    while True:
        try:
            number = float(input(message))

            if number <= 0:
                print("Number must be positive.")
                continue

            return number

        except ValueError:
            print("Please enter a valid number.")



def add_shape(manager):
    print("\nChoose shape:")
    print("1. Square")
    print("2. Rectangle")
    print("3. Circle")
    print("4. Triangle")
    print("5. Hexagon")

    choice = input("Enter your choice: ")

    shape_id = manager.get_next_id()

    if choice == "1":
        side = get_number("Enter side: ")
        shape = Square(shape_id, side)

    elif choice == "2":
        width = get_number("Enter width: ")
        height = get_number("Enter height: ")
        shape = Rectangle(shape_id, width, height)

    elif choice == "3":
        radius = get_number("Enter radius: ")
        shape = Circle(shape_id, radius)

    elif choice == "4":
        base = get_number("Enter base: ")
        height = get_number("Enter height: ")
        side_a = get_number("Enter side A: ")
        side_b = get_number("Enter side B: ")
        side_c = get_number("Enter side C: ")
        shape = Triangle(shape_id, base, height, side_a, side_b, side_c)

    elif choice == "5":
        side = get_number("Enter side: ")
        shape = Hexagon(shape_id, side)

    else:
        print("Invalid choice.")
        return

    manager.create_shape(shape)
    print("Shape added successfully.")




def show_all_shapes(manager):
    shapes = manager.get_all_shapes()

    if not shapes:
        print("No shapes found.")
        return

    for shape in shapes:
        print("\n--------------------")
        print(f"ID: {shape.id}")
        print(f"Type: {shape.shape_type}")
        print(f"Info: {shape.to_dict()}")
        print(f"Area: {shape.get_area()}")
        print(f"Perimeter: {shape.get_perimeter()}")
    

def update_shape_menu(manager):
    shape_id = int(get_number("Enter shape ID to update: "))

    shape_to_update = None

    for shape in manager.get_all_shapes():
        if shape.id == shape_id:
            shape_to_update = shape
            break

    if shape_to_update is None:
        print("Shape not found.")
        return

    if shape_to_update.shape_type == "square":
        side = get_number("Enter new side: ")
        new_data = {"side": side}

    elif shape_to_update.shape_type == "rectangle":
        width = get_number("Enter new width: ")
        height = get_number("Enter new height: ")
        new_data = {"width": width, "height": height}

    elif shape_to_update.shape_type == "circle":
        radius = get_number("Enter new radius: ")
        new_data = {"radius": radius}

    elif shape_to_update.shape_type == "triangle":
        base = get_number("Enter new base: ")
        height = get_number("Enter new height: ")
        side_a = get_number("Enter new side A: ")
        side_b = get_number("Enter new side B: ")
        side_c = get_number("Enter new side C: ")

        new_data = {
            "base": base,
            "height": height,
            "side_a": side_a,
            "side_b": side_b,
            "side_c": side_c
        }

    elif shape_to_update.shape_type == "hexagon":
        side = get_number("Enter new side: ")
        new_data = {"side": side}

    else:
        print("Unknown shape type.")
        return

    success = manager.update_shape(shape_id, new_data)

    if success:
        print("Shape updated successfully.")
    else:
        print("Update failed.")


    
def delete_shape_menu(manager):
    shape_id = int(get_number("Enter shape ID to delete: "))

    success = manager.delete_shape(shape_id)

    if success:
        print("Shape deleted successfully.")
    else:
        print("Shape not found.")

    

def main():
    manager = ShapeManager()

    while True:
        print("\n===== SHAPE CRUD MENU =====")
        print("1. Add shape")
        print("2. Show all shapes")
        print("3. Update shape")
        print("4. Delete shape")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_shape(manager)

        elif choice == "2":
            show_all_shapes(manager)

        elif choice == "3":
            update_shape_menu(manager)

        elif choice == "4":
            delete_shape_menu(manager)

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()