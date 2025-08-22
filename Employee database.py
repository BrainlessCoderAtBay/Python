import json

file = "Test.json"
EmpFile = "EmpList.json"
EmpCompfile = "EmpComplain.json"
CustCompfile = "CustComplain.json"

def write_json(data, file = "Test.json"):
    with open(file, 'w') as outfile:
        json.dump(data, outfile, indent=4)

def add_item(file = "Test.json"):
    item_data = {}
    with open(file, "r") as f:
        temp = json.load(f)
    item_name = input("Enter item name: ")
    item_quantity = input(f"Enter {item_name} quantity: ")
    item_data = {"name": item_name, "quantity": item_quantity}

    temp["items"].append(item_data)

    write_json(temp, file)

def show_data():
    with open(file, "r") as f:
        data = json.load(f)
    info = data["items"]
    no = 1
    for i in info:
        n = i["name"]
        q = i["quantity"]
        print(f"{no}.{n}: {q}")
        no += 1

def delete_item():
    show_data()
    new_data = []

    with open(file, "r") as d:
        temp = json.load(d)
        data_length = len(temp["items"])

    print("Which item do you want to delete?")
    delete_option = input(f"Select between 1-{data_length} to delete: ")

    if not delete_option.isdigit():
        print("Invalid input.")
        return

    delete_index = int(delete_option) - 1

    if delete_index < 0 or delete_index >= data_length:
        print("Input out of range.")
        return

    for i, entry in enumerate(temp["items"]):
        if i != delete_index:
            new_data.append(entry)

    with open(file, "w") as f:
        json.dump({"items": new_data}, f, indent=4)

    print("Item deleted.")

def change_quantity():
    with open(file, "r") as f:
        data = json.load(f)

    items = data["items"]
    if len(items) == 0:
        print("No items available to update.")
        return

    show_data()
    option = input("Enter the number of the item to update quantity: ")

    if not option.isdigit():
        print("Invalid input. Please enter a number.")
        return

    index = int(option) - 1

    if index < 0 or index >= len(items):
        print("Selected item does not exist.")
        return

    new_quantity = input(f"Enter new quantity for {items[index]['name']}: ")
    items[index]["quantity"] = new_quantity

    with open(file, "w") as f:
        json.dump(data, f, indent=4)

    print("Quantity updated successfully.")

def show_emp_data():
    with open(EmpFile, "r") as f:
        data = json.load(f)
    info = data["Employee"]
    no = 1
    for i in info:
        n = i["name"]
        q = i["age"]
        print(f"{no}.{n} ; {q} years old")
        no += 1

def add_emp():
    emp_data = {}
    with open(EmpFile, "r") as f:
        temp = json.load(f)
    emp_name = input("Enter employee name: ")
    emp_age = input(f"Enter {emp_name}'s age: ")
    emp_data = {"name": emp_name, "age": emp_age}

    temp["Employee"].append(emp_data)

    write_json(temp, EmpFile)

def remove_emp():
    show_emp_data()
    new_data = []

    with open(EmpFile, "r") as d:
        temp = json.load(d)
        data_length = len(temp["Employee"])

    print("Which employee do you want to fire?")
    delete_option = input(f"Select between 1-{data_length} to fire: ")

    if not delete_option.isdigit():
        print("Invalid input.")
        return

    delete_index = int(delete_option) - 1

    if delete_index < 0 or delete_index >= data_length:
        print("Input out of range.")
        return

    for i, entry in enumerate(temp["Employee"]):
        if i != delete_index:
            new_data.append(entry)

    with open(EmpFile, "w") as f:
        json.dump({"Employee": new_data}, f, indent=4)

    print("Employee fired.")

def show_cust_comp():
    with open(CustCompfile, "r") as f:
        data = json.load(f)
    info = data["Complain"]
    no = 1
    for i in info:
        n = i["name"]
        q = i["complain"]
        print(f"{no}.{n}:{q}")
        no += 1

def show_emp_comp():
    with open(EmpCompfile, "r") as f:
        data = json.load(f)
    info = data["Complain"]

    for i in info:
        n = i["entry"]
        q = i["complain"]
        print(f"Entry no.{n}:{q}")







def Employee_Database():
    print(f"Welcome to my store")
    print(f"Disclaimer: This is a work in progress project")
    print(f"Any problems are not my problems ")
    begin = input(f"press enter to begin: ")

    if begin == "":
        print("Starting")
        max_attempts = 4
        attempts = 0
        remaining_attempts = 4

        while (attempts < max_attempts):
            Password = input("Enter Password: ")

            if Password == "Manager":
                while True:
                    print("Welcome Manager")
                    print("1.Enter Inventory")
                    print("2.Enter Employee List")
                    print("3.Enter Complain Box")
                    print("4.Exit")
                    prime = input("Enter your choice: ")

                    if prime == "1":
                        while True:
                            print("Welcome to Inventory")
                            print(f"1.Add item")
                            print(f"2.View stock")
                            print(f"3.Change quantity")
                            print(f"4.Remove item")
                            print(f"5.Exit")
                            start = input("Enter your choice: ")

                            if start == "1":
                                while True:
                                    num_of_logs = input("Enter number of logs: ")

                                    for i in range(int(num_of_logs)):
                                        add_item()

                                    back = input("Do you want to add more?(Y/N): ")
                                    if back.upper() == "N":
                                        break
                                    elif back.upper() != "Y":
                                        print("Invalid input")
                                        print("Exiting to menu")
                                        pass

                            elif start == "2":
                                show_data()

                            elif start == "3":
                                while True:
                                    num_upd_of_logs = input("Enter number of logs to update: ")

                                    for i in range(int(num_upd_of_logs)):
                                        change_quantity()

                                    upd_back = input("Do you want to update more?(Y/N): ")
                                    if upd_back.upper() == "N":
                                        break
                                    elif upd_back.upper() != "Y":
                                        print("Invalid input")
                                        print("Exiting to menu")
                                        pass

                            elif start == "4":

                                while True:
                                    num_del_of_logs = input("Enter number of logs to delete: ")

                                    for i in range(int(num_del_of_logs)):
                                        delete_item()

                                    del_back = input("Do you want to delete more?(Y/N): ")
                                    if del_back.upper() == "N":
                                        break
                                    elif del_back.upper() != "Y":
                                        print("Invalid input")
                                        print("Exiting to menu")
                                        pass

                            elif start == "5":
                                pass

                            else:
                                print("Incorrect input.")
                                pass

                            Inventory_back = input("Do you want to go back to Inventory ?(Y/N): ")
                            if Inventory_back.upper() == "N":
                                break
                            elif Inventory_back.upper() != "Y":
                                print("Invalid input")
                                print("Exiting to menu")
                                pass

                    elif prime == "2":
                        while True:
                            print("Welcome to Employee")
                            print(f"1.View employee list")
                            print(f"2.Add employee")
                            print(f"3.Remove employee")
                            print(f"4.Exit")
                            estart = input("Enter your choice: ")

                            if estart == "1":
                                show_emp_data()

                            elif estart == "2":
                                while True:
                                    num_of_emps = input("Enter number of employees to add: ")

                                    for i in range(int(num_of_emps)):
                                        add_emp()

                                    empback = input("Do you want to add more?(Y/N): ")
                                    if empback.upper() == "N":
                                        break
                                    elif empback.upper() != "Y":
                                        print("Invalid input")
                                        print("Exiting to menu")
                                        pass

                            elif estart == "3":
                                while True:
                                    num_of_emps_fire = input("Enter number of employees to fire: ")

                                    for i in range(int(num_of_emps_fire)):
                                        remove_emp()

                                    empfback = input("Do you want to fire more?(Y/N): ")
                                    if empfback.upper() == "N":
                                        break
                                    elif empfback.upper() != "Y":
                                        print("Invalid input")
                                        print("Exiting to menu")
                                        pass

                            elif estart == "4":
                                pass

                            else:
                                print("Incorrect input.")
                                pass

                            Employee_back = input("Do you want to go back to Employee ?(Y/N): ")
                            if Employee_back.upper() == "N":
                                break
                            elif Employee_back.upper() != "Y":
                                print("Invalid input")
                                print("Exiting to menu")
                                pass

                    elif prime == "3":
                        while True:
                            print("Welcome to Complain")
                            print(f"1.View emp complain")
                            print(f"2.Remove emp complain")
                            print(f"3.View cust complain")
                            print(f"4.Remove cust complain")
                            print(f"5.Exit")
                            cstart = input("Enter your choice: ")

                            if cstart == "1":
                                show_emp_comp()

                            elif cstart == "2":
                                pass

                            elif cstart == "3":
                                show_cust_comp()

                            elif cstart == "4":
                                pass

                            elif cstart == "5":
                                pass

                            else:
                                print("Incorrect input.")
                                pass

                            Complain_back = input("Do you want to go back to Complain ?(Y/N): ")
                            if Complain_back.upper() == "N":
                                break
                            elif Complain_back.upper() != "Y":
                                print("Invalid input")
                                print("Exiting to menu")
                                pass


                    elif prime == "4":
                        pass

                    else:
                        print("Incorrect choice")
                        pass

                    Manager_exit = input("Do you want to stay?(Y/N): ")
                    if Manager_exit.upper() == "N":
                        exit()
                    elif Manager_exit.upper() != "Y":
                        print("Invalid Input. Exiting...")
                        exit()

            elif Password == "Employee":
                print("Welcome Employee")
                exit()

            elif Password == "Customer":
                print("Welcome Customer")
                exit()

            else:
                print("Wrong Password")
                attempts += 1
                remaining_attempts -= 1
                if attempts < max_attempts:
                    print("Try again")
                    print(f"attempts remaining {remaining_attempts}")

        if attempts == max_attempts:
            print("No more attempts")
            print("Closing connection")

    else:
        print("Ending")

Employee_Database()