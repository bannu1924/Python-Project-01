# Project 01: Interactive Calculator & Unit Converter

# Function for addition
def addition(a, b):
    return a + b


# Function for subtraction
def subtraction(a, b):
    return a - b


# Function for multiplication
def multiplication(a, b):
    return a * b


# Function for division
def division(a, b):
    if b == 0:
        return "Error! Division by zero is not allowed."
    return a / b


# Function for Kilometer to Miles
def km_to_miles(km):
    return km * 0.621371


# Function for Celsius to Fahrenheit
def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


# Function to get valid number input
def get_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Invalid input! Please enter a valid number.")


# Main program
def main():

    while True:

        print("\n================================")
        print("   CALCULATOR & UNIT CONVERTER")
        print("================================")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Kilometer to Miles")
        print("6. Celsius to Fahrenheit")
        print("7. Exit")
        print("================================")

        choice = input("Enter your choice (1-7): ")

        if choice == "1":
            a = get_number("Enter first number: ")
            b = get_number("Enter second number: ")
            print("Result:", addition(a, b))

        elif choice == "2":
            a = get_number("Enter first number: ")
            b = get_number("Enter second number: ")
            print("Result:", subtraction(a, b))

        elif choice == "3":
            a = get_number("Enter first number: ")
            b = get_number("Enter second number: ")
            print("Result:", multiplication(a, b))

        elif choice == "4":
            a = get_number("Enter first number: ")
            b = get_number("Enter second number: ")
            print("Result:", division(a, b))

        elif choice == "5":
            km = get_number("Enter distance in kilometers: ")
            print("Distance in miles:", km_to_miles(km))

        elif choice == "6":
            celsius = get_number("Enter temperature in Celsius: ")
            print("Temperature in Fahrenheit:",
                  celsius_to_fahrenheit(celsius))

        elif choice == "7":
            print("Thank you for using the program!")
            break

        else:
            print("Invalid choice! Please select between 1 and 7.")


# Run the program
if __name__ == "__main__":
    main()