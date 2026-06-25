# Error Handling and Debugging in Python

print("=== Error Handling and Debugging Demo ===")

# Example 1: Handling division by zero
try:
    num = int(input("Enter a number: "))
    result = 100 / num
    print("Result:", result)

except ZeroDivisionError:
    print("Error: Cannot divide by zero!")

except ValueError:
    print("Error: Please enter a valid integer!")

finally:
    print("Division operation completed.\n")


# Example 2: Handling file errors
try:
    file = open("sample.txt", "r")
    content = file.read()
    print(content)
    file.close()

except FileNotFoundError:
    print("Error: File not found!\n")


# Example 3: Handling list index errors
try:
    numbers = [10, 20, 30, 40]
    index = int(input("Enter list index (0-3): "))
    print("Value:", numbers[index])

except IndexError:
    print("Error: Index out of range!")

except ValueError:
    print("Error: Invalid index entered!")


print("\n=== Debugged Code Example ===")

# Original Bug:
# total = "50" + 20
# print(total)

# Fixed Version:
total = int("50") + 20
print("Correct Total:", total)

print("\nProgram executed successfully.")
