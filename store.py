import json
import os

# The name of the file where data will be stored
DATA_FILE = "pizza_data.json"

def save_data(items, tracker):
    data = {
        "inventory": items,
        "revenue": {
            "cheese_revenue": tracker.cheese_revenue,
            "pepperoni_revenue": tracker.pepperoni_revenue
        }
    }
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return None
#OOP for Revenue/Profit
class Business:
    def __init__(self, start_cash):
        self.cash = start_cash

# TRACKS REVENUE
class FinancialTracker(Business):
    def __init__(self, start_cash, cheese_revenue=0, pepperoni_revenue=0):
        super().__init__(start_cash)
        self.cheese_revenue = cheese_revenue
        self.pepperoni_revenue = pepperoni_revenue

    def record_sale(self, pizza_type, amount):
        if pizza_type == "Cheese":
            self.cheese_revenue += amount
        else:
            self.pepperoni_revenue += amount
        self.cash += amount

    def record_expense(self, amount):
        self.cash -= amount

    def show_report(self):
        print("--- PROFIT & REVENUE REPORT ---")
        print(f"Cheese Revenue: ${self.cheese_revenue}")
        print(f"Pepperoni Revenue: ${self.pepperoni_revenue}")
        print(f"Total Business Cash (Profit): ${self.cash}")
        print("------------------------------")
    def save_state(items, tracker):
            try:
                data = {
                    "inventory": items,
                    "cheese_revenue": tracker.cheese_revenue,
                    "pepperoni_revenue": tracker.pepperoni_revenue
                }
                with open(DATA_FILE, "w") as f:
                    json.dump(data, f, indent=4)
                print(">> [System] Data saved to pizza_data.json") 
            except Exception as e:
                print(f">> [Error] Could not save: {e}")

def main_menu():

    # --- LOAD DATA LOGIC ---
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r") as f:
                saved_data = json.load(f)
                items = saved_data["inventory"]
                # Rebuild tracker from saved values
                tracker = FinancialTracker(
                    items["Cash"], 
                    saved_data["cheese_revenue"], 
                    saved_data["pepperoni_revenue"]
                )
            print(f">> [System] Previous data loaded successfully!")
        except Exception as e:
            print(f">> [System] Error loading file, starting fresh: {e}")
            items = {"Cheese Pizza": 5, "Pepperoni Pizza": 5, "Cash": 10}
            tracker = FinancialTracker(items["Cash"])
    else:
        print(">> [System] No save file found. Initializing new business...")
        items = {"Cheese Pizza": 5, "Pepperoni Pizza": 5, "Cash": 10}
        tracker = FinancialTracker(items["Cash"])

    while True:
        print("Owner: Press 1")
        print("Customer: Press 2")
        decision = input("Customer or Owner? Press Number Associated: ")

        # OWNER SECTION
        if decision == "1":
            password = "SixSeven"
            if input("Enter Password: ") == password:
                print("Add Inventory: Press 1")
                print("Sell Inventory: Press 2")
                print("Display Inventory: Press 3")
                print("Print Sales/Profit Report: Press 4")

                choice = input("Choose Mode: ")

                # ADDING INVENTORY
                if choice == "1":
                    try:
                        x = int(input("How many Cheese? "))
                        y = int(input("How many Pepperoni? "))
                        items["Cheese Pizza"] += x
                        items["Pepperoni Pizza"] += y
                        total_cost = (5*x) + (6*y)
                        tracker.record_expense(total_cost)
                        items["Cash"] = tracker.cash
                        save_data(items, tracker)
                        print("Updated! Here is your new inventory!")
                        print(items)
                    except ValueError:
                        print("Bruh, not an integer. Restart!")

                # SELLING INVENTORY (Manual Owner Sale)
                elif choice == "2":
                     try:
                        x = int(input("How many Cheese? "))
                        y = int(input("How many Pepperoni? "))
                        items["Cheese Pizza"] -= x
                        items["Pepperoni Pizza"] -= y

                        if items["Cheese Pizza"] < 0 or items["Pepperoni Pizza"] < 0:
                            print("Not enough pizza in stock to sell that many!")
                            # Reset inventory if it went negative
                            items["Cheese Pizza"] += x
                            items["Pepperoni Pizza"] += y
                        else:
                            total_sale = (10*x) + (12*y)
                            tracker.record_sale("Cheese", 10*x)
                            tracker.record_sale("Pepperoni", 12*y)
                            items["Cash"] = tracker.cash
                            save_data(items, tracker)
                            print("Updated! Here is your new inventory!")
                            print(items)
                     except ValueError:
                        print("Bruh, not an integer. Restart!")

                # DISPLAY INVENTORY
                elif choice == "3":
                    print(items)

                # PROFIT/SALES Report
                elif choice == "4":
                    tracker.show_report()

                else:
                    print("PICK SOMETHING!!!")
            else:
                print("REJECTED")

        # CUSTOMER SECTION
        if decision == "2":
            print("Welcome! What would you like to buy?")
            print("Cheese: Press 1, Pepperoni: Press 2")
            option = input("Choose Item: ")

            # CUSTOMER PICKS CHEESE
            if option == "1":
                try:
                    x = int(input("How many Cheese Pizzas? "))
                    if items["Cheese Pizza"] >= x:
                        items["Cheese Pizza"] -= x
                        cheese_cost = 10 * x
                        salestax = (0.07 * cheese_cost)
                        total_cost = cheese_cost + salestax
                        tracker.record_sale("Cheese", cheese_cost)
                        items["Cash"] = tracker.cash
                        save_data(items, tracker)
                        print(f"Purchase of Cheese Pizza for {total_cost} complete!")
                        print("---RECEIPT---")
                        print(f"Cheese Pizza (x{x}): {cheese_cost}")
                        print(f"Sales Tax: {salestax:.2f}")
                        print(f"Total: {total_cost}")
                        print("Thank you for choosing us!")
                        print("_____________")
                    else:
                        print("Sorry, No Pizza Available!")
                except ValueError:
                    print("Sorry, not a valid number of pizzas!")

            # CUSTOMER PICKS PEPPERONI
            elif option == "2":
                try:
                    y = int(input("How many Pepperoni Pizzas? "))
                    if items["Pepperoni Pizza"] >= y:
                        items["Pepperoni Pizza"] -= y
                        pepperoni_cost = 12 * y
                        salestax = (0.07 * pepperoni_cost)
                        total_cost = pepperoni_cost + salestax
                        tracker.record_sale("Pepperoni", pepperoni_cost)
                        items["Cash"] = tracker.cash
                        save_data(items, tracker)
                        print(f"Purchase of Pepperoni Pizza for {total_cost} complete!")
                        print("---RECEIPT---")
                        print(f"Pepperoni Pizza (x{y}): {pepperoni_cost}")
                        print(f"Sales Tax: {salestax:.2f}")
                        print(f"Total: {total_cost}")
                        print("Thank you for choosing us!")
                        print("_____________")
                    else:
                        print("Sorry, No Pizza Available!")
                except ValueError:
                    print("Sorry, not a valid number of pizzas!")

if __name__ == "__main__":
    main_menu()


