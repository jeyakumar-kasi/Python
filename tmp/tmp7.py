# -*- coding: utf-8 -*-
"""
Created on Tue Feb 27 10:19:27 2024

@author: Jeyak
"""

def f(*args, **kwargs):
    response = {}
    if len(args) == 2 and isinstance(args[1], int):
        # Error
        message, code, *results = args
    else:
        # success
        if len(args) == 1:
            # given results only
            results = args[0]
            message, code = 'OK', 200
        elif len(args) == 2:
            # given results & message
            code = 200
            results, message = args
        else:
            results, message, code = args

    
    print(results or {}, message, code)
    
    
    
f('Error', 203)

# f('hello')
# f('hello', 'Success')
# f('hello', 'Ok', 200)



# class LegalComm:
    
#     def __init__(self, name, **kwargs):
#         self.name = None
#         self.kwargs = kwargs
        
#     def f(self):
#         print("NAme: ", self.name)
#         for k, v in self.kwargs['user'].items():
#             print(k, v)
            

# a = LegalComm(name="JK", user={"email": "jk@gmail.com"})
# a.f()

