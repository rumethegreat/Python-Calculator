# Simple Python Calculator

def calculator():
    print("Simple Python Calculator")
    print("Enter 'quit' to exit\n")
    
    while True:
        # Get user input
        num1 = input("Enter first number: ")
        if num1.lower() == 'quit':
            break
            
        operator = input("Enter operator (+, -, *, /): ")
        if operator.lower() == 'quit':
            break
            
        num2 = input("Enter second number: ")
        if num2.lower() == 'quit':
            break
        
        try:
            # Convert to numbers
            num1 = float(num1)
            num2 = float(num2)
            
            # Perform calculation
            if operator == '+':
                result = num1 + num2
            elif operator == '-':
                result = num1 - num2
            elif operator == '*':
                result = num1 * num2
            elif operator == '/':
                if num2 == 0:
                    print("Error: Cannot divide by zero!\n")
                    continue
                result = num1 / num2
            else:
                print("Invalid operator! Use +, -, *, or /\n")
                continue
            
            # Display result
            print(f"Result: {num1} {operator} {num2} = {result}\n")
            
        except ValueError:
            print("Error: Please enter valid numbers!\n")
        except Exception as e:
            print(f"An error occurred: {e}\n")


if __name__ == "__main__":
    calculator()