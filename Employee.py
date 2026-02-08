class Employee:
    def __init__(self):
        print("Employee Called")
    def __del__(self):
        print("Destructor called...")
def Create_obj():
    print("Making object...")
    obj = Employee
    print("Function End...")
    return obj
print("Calling Create_obj() Function...")
obj = Create_obj()
print("Program End...")