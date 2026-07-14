# main.py
from math_operations import add, subtract, multiply, divide

def main():
    print("Welcome to Math Solver!")
    while True:
        print("Select operation:")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Exit")

        choice = input("Enter choice (1/2/3/4/5): ")

        if choice in ['1', '2', '3', '4']:
            num1 = float(input("2: "))
            num2 = float(input("1: "))

            if choice == '1':
                print(f"The result is: {add(num1, num2)}")
            elif choice == '2':
                print(f"The result is: {subtract(num1, num2)}")
            elif choice == '3':
                print(f"The result is: {multiply(num1, num2)}")
            elif choice == '4':
                print(f"The result is: {divide(num1, num2)}")
        elif choice == '5':
            print("Exiting...")
            break
        else:
            print("Invalid input, please try again.")

if __name__ == "__main__":
    main()
