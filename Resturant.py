#-----Menu(main_menu)-----
def menu():
    try:
        print("\nMain Menu\n1.Food\n2.Fast Food\n3.Drink\n4.Exit\n.........")
        input_menu=int(input("Enter your choice: "))
        if input_menu==1:
            food()
        elif input_menu==2:
            fast_food()
        elif input_menu==3:
            drink()
        elif input_menu==4:
            pass
    except ValueError:
        print("Invalid Choice\n")

#-----food(main_menu)-----
def food():
    try:
        print("")
        with open("food.txt", "r",encoding="UTF-8") as f:
            for index,item in enumerate(f,start=1):
                food,price=item.strip().split(",")
                print(f"{index}.{food}------>{price}")
    except ValueError:
        print("😔Food Not Found\n")

    print("1.Order\n2.Exit\n.........")
    order_food = int(input("Enter your choice: "))
    if order_food == 1:
        order_food()
    elif order_food == 2:
        exit()
def order_food():
    global food_order
    food_order=str(input("Enter your choice(f.e. 1,2,3): "))

#-----fast_food(main_menu)-----
def fast_food():
    try:
        with open("fast_food.txt","r",encoding="UTF-8") as f:
            for index,item in enumerate(f,start=1):
                fast_food,price=item.strip().split(",")
                print(f"{index}.{fast_food}------>{price}")
    except ValueError:
        print("😔Fast Food Not Found\n")
    print("1.Order\n2.Exit\n.........")
    order_fast_food = int(input("Enter your choice: "))
    if order_fast_food == 1:
        order_fastfood()
    elif order_fast_food == 2:
        exit()
def order_fastfood():
    global fast_food_order
    fast_food_order=str(input("Enter your choice(f.e. 1,2,3): "))

#-----drink(main_menu)-----
def drink():
    try:
        with open("drink.txt","r",encoding="UTF-8") as f:
            for index,item in enumerate(f,start=1):
                drink,price=item.strip().split(",")
                print(f"{index}.{drink}------>{price}")
    except ValueError:
        print("😔Drink Not Found\n")
    print("1.Order\n2.Exit\n.........")
    order_drink = int(input("Enter your choice: "))
    if order_drink == 1:
        order_drink()
    elif order_drink == 2:
        exit()
def order_drink():
    global drink_order
    drink_order=str(input("Enter your choice(f.e. 1,2,3): "))

#-----order(final)-----
def order_final():
    global order_final
    try:
        user_name = str(input("Enter your name: "))
        user_phon= str(input("Enter your telephone: +98"))
        user_postcode= str(input("Enter your postcode: "))
        user_address=str(input("Enter your address: "))

        with open(f"{user_name}.txt","w",encoding="UTF-8") as f:
            f.write(f"Name:{user_name}\n,Phone number:{user_phon}\n,Postcode:{user_postcode}\n,Address:{user_address}\n,food order:{order_food()}\n,"
                    f"fast food order:{fast_food()}\n,drink order:{drink_order}\n")
    except ValueError:
        print("Order Not Found\n")


#-----exit-----
def exit():
    pass

#---------Manager---------
def Manager():
    while True:
        try:
            print("\n1.Add(menu)\n2.Update(menu)\n3.Delete(menu)\n4.Exit\n.........")
            input_manage=int(input("Enter your choice: "))
            if input_manage==1:
                Add()
            elif input_manage==2:
                Update()
            elif input_manage==3:
                Delete()
            elif input_manage==4:
                break
        except ValueError:
            print("Invalid Choice\n")

#----add_food----
def Add():
    def Food_Add():
        try:
            input_food=str(input("Enter your Food: "))
            input_price_food=str(input("Enter your Price: "))
            with open("food.txt","a",encoding="UTF-8") as f:
                f.write(f"{input_food.strip()},{input_price_food.strip()}\n")
        except ValueError:
            print("Invalid Choice\n")

    def Fast_Food_Add():
        try:
            input_fast_food=str(input("Enter your Fast Food: "))
            input_price_fast_food=str(input("Enter your Price: "))
            with open("fast_food.txt","a",encoding="UTF-8") as f:
                f.write(f"{input_fast_food.strip()},{input_price_fast_food.strip()}\n")
        except ValueError:
            print("Invalid Choice\n")

    def Drink_Add():
        try:
            input_Drink=str(input("Enter your Drink: "))
            input_price_Drink=str(input("Enter your Price: "))
            with open("drink.txt","a",encoding="UTF-8") as f:
                f.write(f"{input_Drink.strip()},{input_price_Drink.strip()}\n")
        except ValueError:
            print("Invalid Choice\n")

    print("\n1.Food\n2.Fast Food\n3.Drink\n4.Exit\n.........")
    input_add=int(input("Enter your choice: "))
    if input_add==1:
        Food_Add()
    elif input_add==2:
        Fast_Food_Add()
    elif input_add==3:
        Drink_Add()
    elif input_add==4:
        exit()

#----update_food----
def Update():
    def Food_Update():
        try:
            input_food_update=str(input("Enter your Food: "))
            input_price_food_update=str(input("Enter your  new Price: "))
            with open("food.txt","r",encoding="UTF-8") as f:
                lines = f.readlines()
            newline=[f"{food},{input_price_food_update}" if input_food_update.lower()==food.lower() else line for line in lines for food,price in [line.strip().split(",")]]
            if lines==newline:
               print("food not found\n")
            else:
                with open("food.txt", "w", encoding="UTF-8") as f:
                    f.writelines(newline)
                    print("food updated\n")
        except ValueError:
            print("Invalid Choice\n")
    def Fast_Food_Update():
        try:
            input_fast_food_update = str(input("Enter your Food: "))
            input_price_fast_food_update = str(input("Enter your  new Price: "))
            with open("fast_food.txt", "r", encoding="UTF-8") as f:
                lines = f.readlines()
            newline = [f"{food},{input_price_fast_food_update}" if input_fast_food_update.lower() == food.lower() else line for
                       line in lines for food, price in [line.strip().split(",")]]
            if lines == newline:
                print("fastfood not found\n")
            else:
                with open("fast_food.txt", "w", encoding="UTF-8") as f:
                    f.writelines(newline)
                    print("fastfood updated\n")
        except ValueError:
            print("Invalid Choice\n")
    def Drink_Update():
        try:
            input_drink_update = str(input("Enter your Food: "))
            input_price_drink_update = str(input("Enter your  new Price: "))
            with open("drink.txt", "r", encoding="UTF-8") as f:
                lines = f.readlines()
            newline = [f"{food},{input_price_drink_update}" if input_drink_update.lower() == food.lower() else line for
                       line in lines for food, price in [line.strip().split(",")]]
            if lines == newline:
                print("drink not found\n")
            else:
                with open("drink.txt", "w", encoding="UTF-8") as f:
                    f.writelines(newline)
                    print("drink updated\n")
        except ValueError:
            print("Invalid Choice\n")

    print("\n1.Food\n2.Fast Food\n3.Drink\n4.Exit\n.........")
    input_update = int(input("Enter your choice: "))
    if input_update==1:
        Food_Update()
    elif input_update==2:
        Fast_Food_Update()
    elif input_update==3:
        Drink_Update()
    elif input_update==4:
        exit()

#----Delete_food----
def Delete():
    def Food_Delete():
        try:
            input_food_to_delete = input("Enter the name of the food to delete: ")
            with open("food.txt", "r", encoding="utf-8") as f:
                lines = f.readlines()
            for i, line in enumerate(lines):
                food, price = line.strip().split(",")
                if input_food_to_delete.lower() == food.lower():
                    del lines[i]
                    with open("food.txt", "w", encoding="utf-8") as f:
                        f.writelines(lines)
                    print("✅ Food deleted successfully.")
                    break
            else:
                print("❌ Food not found.")
        except ValueError:
            print("Invalid Choice\n")
    def Fast_Food_Delete():
        try:
            input_fast_food_to_delete = input("Enter the name of the fast food to delete: ")
            with open("fast_food.txt", "r", encoding="utf-8") as f:
                lines=f.readlines()

            for i, line in enumerate(lines):
                fast_food, price = line.strip().split(",")
                if input_fast_food_to_delete.lower() == fast_food.lower():
                    del lines[i]
                    with open("fast_food.txt", "w", encoding="utf-8") as f:
                        f.writelines(lines)
                        print("✅ Food deleted successfully.")
                else:
                    print("❌ Food not found.")
        except ValueError:
            print("Invalid Choice\n")
    def Drink_Delete():
        try:
            input_drink_to_delete = input("Enter the name of the drink to delete: ")
            with open("drink.txt", "r", encoding="utf-8") as f:
                lines = f.readlines()
                for i,line in enumerate(lines):
                    drink, price = line.strip().split(",")
                    if input_drink_to_delete.lower() == drink.lower():
                        del lines[i]
                        with open("drink.txt", "w", encoding="utf-8") as f:
                            f.writelines(lines)
                            print(  print("✅ Food deleted successfully."))
                else:
                    print("❌ Food not found.")
        except ValueError:
            print("Invalid Choice\n")

    print("\n1.Food\n2.Fast Food\n3.Drink\n4.Exit\n.........")
    input_delete = int(input("Enter your choice: "))
    if input_delete==1:
        Food_Delete()
    elif input_delete==2:
        Fast_Food_Delete()
    elif input_delete==3:
        Drink_Delete()
    elif input_delete==4:
        exit()

#---------main_page---------
while True:
    print("Menu\n1.Menu\n2.Manager(menu)\n3.Exit\n..............")
    try:
        input_main=int(input("Enter your choice: "))
        if input_main==1:
            menu()
        elif input_main==2:
            Manager()
        elif input_main==3:
            order_final()
            break
    except ValueError:
        print("\n")
        continue