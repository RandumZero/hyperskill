#--- Class
class CoffeeMachine():

    def __init__(self, input_callback):
        # --- Variables
        self.get_user_input = input_callback
        self.water = 400
        self.milk = 540
        self.beans = 120
        self.cups = 9
        self.money = 550
        self.machine_state = "listening"

    def update_status(self, menu_choice):
        if menu_choice == "buy":
            if self.machine_state == "listening":
                self.machine_state = "buying"
                return self.buy_coffee()
        elif menu_choice == "fill":
            self.machine_state = "filling"
            return self.fill_machine()
        elif menu_choice == "take":
            self.machine_state = "taking"
            return self.take_money()
        elif menu_choice == "remaining":
            self.machine_state = "remaining"
            return self.remaining_stock()
        elif menu_choice == "exit":
            return "exit"

        return


    def buy_coffee(self):
        user_response = self.get_user_input("\nWhat do you want to buy? 1 - espresso, 2 - latte, 3 - cappuccino:")

        if user_response == "1":
            water, milk, bean, cups, money = 250, 0, 16, 1, 4
        if user_response == "2":
            water, milk, bean, cups, money = 350, 75, 20, 1, 7
        if user_response == "3":
            water, milk, bean, cups, money = 200, 100, 12, 1, 6
        if user_response == "back":
            return "\n"

        resources = self.check_resources(water, milk, bean, cups)

        if resources == "I have enough resources, making you a coffee!\n":
            self.water -= water
            self.milk -= milk
            self.beans -= bean
            self.cups -= cups
            self.money += money

            self.machine_state = "listening"
            return resources
        else:
            self.machine_state = "listening"
            return resources

    def fill_machine(self):
        water_add = self.get_user_input("\nWrite how many ml of water you want to add:")
        milk_add = self.get_user_input("Write how many ml of milk you want to add:")
        coffee_add = self.get_user_input("Write how many grams of coffee beans you want to add:")
        cup_add = self.get_user_input("Write how many disposable cups you want to add: ")

        self.water += int(water_add)
        self.milk += int(milk_add)
        self.beans += int(coffee_add)
        self.cups += int(cup_add)

        self.machine_state = "listening"

        return "\n"

    def take_money(self):
        self.money = 0
        self.machine_state = "listening"
        return f"I gave you ${self.money}"

    def remaining_stock(self):
        self.machine_state = "listening"
        return(
            "\nThe coffee machine has:\n"
            f"{self.water} ml of water\n"
            f"{self.milk} ml of milk\n"
            f"{self.beans} g of coffee beans\n"
            f"{self.cups} disposable cups\n"
            f"${self.money} of money\n"
        )

    def check_resources(self, water, milk, coffee, cups):
        if self.water < water:
            return "Sorry, not enough water!\n"
        if self.milk < milk:
            return "Sorry, not enough milk!\n"
        if self.beans < coffee:
            return "Sorry, not enough coffee beans!\n"
        if self.cups < cups:
            return "Sorry, not enough disposable cups!\n"
        else:
            return "I have enough resources, making you a coffee!\n"

#--- Main
def prompt_user(prompt_message):
    return input(prompt_message)

def main():
    coffee_machine = CoffeeMachine(input_callback=prompt_user)

    while True:
        menu_choice = input("Write action (buy, fill, take, remaining, exit):")
        response = coffee_machine.update_status(menu_choice)
        if response == "exit":
            break
        print(response)

if __name__ == '__main__':
    main()
