import math

# ------ CONTEXT

print("""
Welcome! This calculator will tell you exactly how much pizza 
you're getting for your buck.

Here's how it works:
1. You enter the pizza's diameter — the only measurement most 
   places give you. From that, we calculate the total area 
   --much more meaningful than diameter-- in square inches 
   (sq in) using the formula for a circle.
2. Then you'll enter the price. If there's a discount, we'll 
   adjust the price based on percentage-off, flat amount off, 
   or buy-one-get-one deals.
3. Finally, we'll divide the total pizza area by the final 
   price to show you how many sq in of pizza you're getting 
   per dollar.

Alright, let's get started!
""")

# ------ FUNCTIONS:

# CLEANUP:
def get_float(prompt):
    while True:
        try:
            value = float(input(prompt).strip())
            if value < 0:
                print("Please enter a positive number.")
                continue
            return value
        except ValueError:
            print("Invalid input: Please enter numerical.")

def get_int(prompt):
    return int(get_float(prompt))

# CALCULATIONS:
def calc_area(diameter):
    return round(math.pi * (diameter / 2) ** 2, 2)

def calc_pizza_value(area, price):
    return round(area / price, 2)

# DISCOUNTS:
def calc_percent(orig_price, discount):
    return round(orig_price * (1 - (discount / 100)), 2)

def calc_flat(orig_price, discount):
    return round(orig_price - discount, 2)

def calc_bogo(orig_price, buy_num, discount_num, discount):
    return round((orig_price * buy_num) + ((orig_price * (1 - (discount / 100))) * discount_num), 2)

# LAST PRINT
def print_bogo():
    print(
        f'\nFor {total_num} {diameter}" each at ${price} '
        f'with buy {buy_num} get {discount_num} {discount}% off '
        f'you get {pizza_value} square inches per dollar!')

def print_notbogo():
    print(f"""
    A {diameter}" inch pizza for ${price}
    gets you {pizza_value} sq in of pizza per dollar!
    """)


# PROGRAM LOOP
def end_program_when():
    play_again = input("\nCalculate again?\n[ yes / enter any key to exit ]\n").strip().lower()
    if play_again == 'yes':
        return True
    else:
        return False

# ------ THE CODE:
end_program = True
while end_program == True:
    diameter = get_float('Enter diameter:\n')
    area = calc_area(diameter)

    print(f"Sweet! So half of {diameter}, some fancy pi stuffs")
    print(f"Boom: {area} sq in of pizza!")

    while True:
        if_discount = input('\nAny discounts? \n[ y / n ]\n').strip().lower()

        if if_discount in ('y', 'n'):
            break
        else:
            print("\nInvalid input: Enter [ y / n \n")
        
    if if_discount == 'y':
        while True:
            type_discount = input('\nPercentage off? Flat amount off? BOGO deal?\n[ percentage / flat / bogo]\n').strip().lower()

            if type_discount in ('percentage', 'flat', 'bogo'):
                break
            else:
                print("\nInvalid input: Enter [ percentage / flat / bogo ]\n")

        orig_price = get_float("\nEnter original price:\n")

        # ---- DISCOUNT TYPE CONDITIONAL
        if type_discount == 'percentage':
            discount = get_float("\nEnter discount percentage -- e.g. 10 for 10% off:\n")

            price = calc_percent(orig_price, discount)
            pizza_value = calc_pizza_value(area, price)

            print_notbogo()

        elif type_discount == 'flat':
            discount = get_float("\nEnter discount amount:\n")

            price = calc_flat(orig_price, discount)
            pizza_value = calc_pizza_value(area, price)

            print_notbogo()

        elif type_discount == 'bogo':
            buy_num = get_int("\nEnter how many pizzas must be bought at full price:\n")
            discount_num = get_int("Enter how many pizzas you'll get at discounted price:\n")
            discount = get_float("\nEnter discount percentage -- 10 for 10% off | 100 for free:\n")
            
            price = calc_bogo(orig_price, buy_num, discount_num, discount)
            pizza_value = calc_pizza_value(area, price)
            total_num = buy_num + discount_num
            
            print_bogo()
            
    elif if_discount == 'n':
        price = get_float("\nEnter price:\n")
        pizza_value = calc_pizza_value(area, price)

        print_notbogo()

    end_program = end_program_when()

# ------ NOTE
# while is if block loop that repeats unless break or return
# while True means keep running these conditions as long as they remain true. 
# while False follows the logic ^

# try is for doing a code that might break, it is couples with except
# except is for when code breaks and tells how to handle it
# ValueError is the type of exception, can have multiple except handling different input types

# in works different when checking str, list, tuple: string - exists in, tuple/list - exact

# if not False -> True, last code of program runs

# ------ NOTE: issues to be fixed for next time if there is a next time
# does not account for people entering discount percentages greater than 100