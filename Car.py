class Car:
    def __init__(car, cid, name, make, body, year, value):
        car.cid = cid
        car.name = name
        car.make = make
        car.body = body
        car.year = year
        car.value = value

    def __str__(car):
        return f"{car.cid}{car.name}{car.make}{car.body}{car.year}{car.value}"


def load_data(filename):
    cars = []
    try:
        with open(filename, "r") as file:
            for line in file:
                cid, name, make, body, year, value = line.strip().split(",")
                cars.append(Car(int(cid), name, make, body, int(year), float(value)))
    except FileNotFoundError:
        pass
    return cars


def save_data(cars, filename="data.txt"):
    with open(filename, "w") as f:
        for c in cars:
            f.write(f"{c.cid},{c.name},{c.make}, {c.body},{c.year},{c.value}\n")
    print("Data saved to local file successfully!")


def id_exists(cars, cid):
    return any(c.cid == cid for c in cars)


def already_registered(cars, name, make, body, year, value):
    name = name.strip().lower()
    make = make.strip().lower()
    body = body.strip().lower()
    return any(
        c.name.strip().lower() == name and
        c.make.strip().lower() == make and
        c.body.strip().lower() == body and 
        int(c.year) == int(year) and
        float(c.value) == int(value)
        for c in cars
    )


def show_main_menu():
    print("Welcome to the cars inventory system")
    print("What would you like to do today?")
    print("1 - Add a car") 
    print("2 - Search for car") 
    print("3 - Edit car info") 
    print("4 - Remove a car") 
    print("5 - Print the car list") 
    print("6 - Save data to file") 
    print("0 - Exit")
    return input().strip()


def add_cars(cars):
    while True:
        print("Enter id of the car, followed by the car's information.")
        cid = int(input("Id:\n").strip())

        name = input("Car name:\n").strip()
        make = input("Car make:\n").strip()
        body = input("Car body: \n").strip()
        year = int(input("Car year:\n").strip())
        value = float(input("Car value:\n").strip())

        if id_exists(cars, cid):
            print("Incorrect Id. Id already exist in the system.")
        elif already_registered(cars, name, make, body, year, value):
            print("The car is already registered. No action is required..")
        else:
            cars.append(Car(cid, name, make, body, year, value))
            print("Car registered in the system")
            print(str(cid) + " " + name + " " + make + " " + body+ " " + str(year) + " " + str(value))

        more = input("Do you want to add more cars? y(yes)/n(no)\n").strip().lower()
        if more in ("n", "no"):
            break


def search_menu(cars):
    while True:
        print("To search using the Id enter 1. To search using the car name enter 2. Enter -1 to return to the previous menu")
        choice = input().strip()

        if choice == "-1":
            return

        if choice == "1":
            cid = int(input("Please Enter the id of the car:\n").strip())
            c = search_by_id(cars, cid)
            if c:
                print("Car found ", c)
            else:
                print("Car not found")

        elif choice == "2":
            name = input("Please enter the name of the car:\n").strip()
            c = search_by_name(cars, name)
            if c:
                print("Car found ", c)
            else:
                print("Car not found")
        else:
            pass


def search_by_id(cars, cid):
    for c in cars:
        if c.cid == cid:
            return c
    return None


def search_by_name(cars, name):
    name = name.strip().lower()
    for c in cars:
        if c.name.strip().lower() == name:
            return c
    return None


def edit_car(cars):
    while True:
        cid = int(input("Enter the id of the car. Enter -1 to return to the previous menu\n").strip())
        if cid == -1:
            return

        c = search_by_id(cars, cid)
        if not c:
            print("Student not found")
            continue

        c.name = input("Car name:\n").strip()
        c.make = input("Car make:\n").strip()
        c.body = input("Car body:\n").strip()
        c.year = int(input("Car year:\n").strip())
        c.value = float(input("Car value:\n").strip())

        print("Cars's new info is ", c)


def remove_cars(cars):
    while True:
        print("Enter id of the car that you want to remove from the car's registry.\n")
        cid = int(input("id:\n").strip())

        for i, c in enumerate(cars):
            if c.cid == cid:
                cars.pop(i)
                print("Car removed")
                break
        else:
            print("Car not found")

        more = input("Do you want to remove more cars?y(yes)/n(no)").strip().lower()
        if more in ("n", "no"):
            break


def print_cars(cars):
    if not cars:
        print("No cars in the system.")
        return
    for c in cars:
        print(c)


def main():
    cars = load_data("data.txt")

    while True:
        choice = show_main_menu()

        if choice == "1":
            add_cars(cars)
        elif choice == "2":
            search_menu(cars)
        elif choice == "3":
            edit_car(cars)
        elif choice == "4":
            remove_cars(cars)
        elif choice == "5":
            print_cars(cars)
        elif choice == "6":
            save_data(cars, "data.txt")
        else:
            pass

        cont = input("What you like to continue(y/yes), or exit the program(n/no)?\n").strip().lower()
        if cont in ("n", "no"):
            break


main()