# def deco_example(func):
#     def wrapper():
#         print("Before ")
#         func()
#         print("After")
#         return wrapper
    
# @deco_example
# def greet():
#     print("Hello World")

#     greet()




def changecase(func):
    def myinner():
        return func().upper()
    return myinner

@changecase
def myfunction():    
    return "Hello World"

@changecase
def otherfunct():
    return "Bye Bye"

print(myfunction())
print (otherfunct())

