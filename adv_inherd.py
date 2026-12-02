# class Parent:
#     def __init__(self, name):
#         self.name = name


# class Child(Parent):
#     def __init__(self, name, age):
#         super().__init__(name)
#         self.age = age


# obj = Child("Paresh", 22)

# print(obj.name)
# print(obj.age)


# class Student:
#     def __init__(self, marks):
#         self._marks = marks

#     @property
#     def marks(self):
#         return self._marks

#     @marks.setter
#     def marks(self, value):
#         if 0 <= value <= 100:
#             self._marks = value
#         else:
#             raise ValueError("Marks must be 0 to 100")


# s1 = Student(85)

# print(s1.marks)

# s1.marks = 95

# print(s1.marks)


 