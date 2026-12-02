class InvalidMarksError(Exception):
    pass

try:
    marks = int(input("Enter marks: "))
    if marks < 0 or marks > 100:
        raise InvalidMarksError("Invalid marks")

    print("Pass" if marks >= 40 else "Fail")

except ValueError:
    print("Enter valid marks")
except InvalidMarksError as e:
    print(e)
finally:
    print("Program finished")