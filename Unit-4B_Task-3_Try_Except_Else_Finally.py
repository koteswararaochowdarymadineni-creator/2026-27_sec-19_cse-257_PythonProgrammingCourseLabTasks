try:
    text = input("Enter a number: ")
    num = int(text)

except ValueError:
    print("Invalid input! Please enter an integer.")

else:
    print("Square =", num * num)

finally:
    print("Program finished")