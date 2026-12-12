
def hello(symbol):
    def wrapper1(func):
        def wrapper2(*args, **kwargs):
            return func(*args, *kwargs) + symbol
        return wrapper2
    return wrapper1

@hello('!,...') # Execute 2nd
@hello('----')  #    "   1st 
def welcome(name):
    return "Welcome " + name

x = welcome("Jeyakumar")
print(x)  # O/p: Welcome Jeyakumar----!,...


