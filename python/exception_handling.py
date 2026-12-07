# Accept input and handle exceptions

try:
    number = int(input("Enter a positive number: "))

    if number <= 0:
        raise ValueError("Number must be positive.")

    print(f"Your number is {number}.")
    print(f"Square is {number ** 2}")

except ValueError as error:
    print("Error:", error)

finally:
    print("Program execution completed.")
