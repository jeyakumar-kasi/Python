# -*- coding: utf-8 -*-

# class MyClass:
#     def __new__(cls, *args, **kwargs):
#         # Create new object.
        
#         # when you need to control the creation of the object. For example, you might want to use __new__ to:
#         # Ensure that the object is of a certain type.
#         # Set the object’s initial state.
#         # Prevent the object from being created.
#         instance = super().__new__(cls)
#         return instance


# class Person:
#     def __new__(cls, name, age): # Static method. Called before '__init__()'
#         print('Creating new instance or object.')
#         new_instance = super().__new__(cls)
#         return new_instance
    
#     def __init__(self, name, age):
#         # Initialize an attributes.
#         self.name = name
#         self.age = age
        
    
        
#     def __call__(self):
#         print(f"Name: {self.name} | Age: {self.age}")
    
# p = Person(name="Alice", age=25)
# # p = Person("Alice", 25)

# p()


# -----------------------------------------
# from flask import Flask, render_template
# app = Flask(__name__)

# def inc(f):
#     def d(r, m):
#         def wrapper(*args, **kwargs):
#             # kwargs['mark'] += 10
#             f(*args, **kwargs)
#             return f
#         return wrapper
#     return d


# # def inc(a, b):
# #     def decorator(fn):
# #         def wrapper(*args, **kwargs):
# #             print("Before decorator")
# #             print("The value", a, b)
# #             fn(*args, **kwargs)
# #             print("After decorator")
# #             return fn
# #         return wrapper
# #     return decorator

# @app.route('/score/<int:mark>', methods=['GET'])
# @inc
# def calc(request, mark):
#     return render_template('calc.html', score=mark)

# if __name__ == '__main__':
#     app.run(debug=True)
# -----------------------------------------    


# def f(a):
#     a[0] += 51
#     b[0] += 51
    
# a = [1000]
# b = a
# f(a)
# print(a)
# print(b)  

# # O/p:
# [1102]
# [1102]

# -----------------------------------------
    




