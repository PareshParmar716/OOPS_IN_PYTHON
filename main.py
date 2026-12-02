# class Employee:
#     # special method/magic method /dunder method also called constructor
#     def __init__(self, name, id, dept, salary, desigation):
#         self.name = name
# #         self.id = id
# #         self.dept = dept
# #         self.salary = salary
# #         self.desigation = desigation


# Employee1 = Employee("parmar paresh ", 122, "IT", 50000000000, "AI/ML Enginner")

# print(Employee1)


class Employee:
    # special method/magic method /dudner method aslo called constuctor
    def __init__(self):
        

        # print("Started Executing  attributes and Data\n")
        self.name = "PARESH PARMAR"
        self.id = 121
        self.dept = "AI/ML Engineer"
        self.salary = 1200000
        # print("Started Exicuting attribute and data \n")

    def travel(
        self,
    ):  # this is instance method add summthing in class without using self keyword we can not acceses
        print(
            f"{self.name} is travelling to  in his {self.dept}department with salaty hare is used {self.salary}\n"
        )
        print("This Travel function was called manuvally and \n ")


# creating object of class instance of the class
paresh = Employee()

# printfing the object of class and also calling the instance method of the class attribute
# print(paresh.name)
print(id(paresh))

# #calling a method  paresh.travel("new york")
paresh.travel()


# print(id(paresh)) (both are same id in memory ) 2561846113488
# print(id(self)) 2561846113488
