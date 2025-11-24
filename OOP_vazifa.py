# 1
class Book:
    def __init__(self, author,name,price):
        self.author=author
        self.name=name
        self.price=price

book = Book("Alisher Navoiy", "Xamsa", 50000)
print(book.author)
print(book.name)
print(book.price)

# 2
class Person:
    def __init__(self, name,age):
        self.name=name
        self.age=age
    
person = Person("Muhammadamin", 15)
print(person.name)
print(person.age)

# 3
class Rectangle:
    def __init__(self,uzunlik,kenglik):
        self.uzunlik=uzunlik
        self.kenglik=kenglik
    
    def hisoblash(self):
        return self.uzunlik * self.kenglik
    
rectangle = Rectangle(7, 15)
print("ko'paytma", rectangle.hisoblash())



# 4
class Test:
    def __init__(self,x):
        self.x=x

test =Test(7)
print("x natija =", test.x)

# 5
class A_sinf:
    def __init__(self,):
        self.type = "Men A sinfdanman"

class B_sinf:
    def __init__(self,):
        self.type ="Men B sinfdanman"


a_sinf = A_sinf()
b_sinf = B_sinf()

print(a_sinf.type)
print(b_sinf.type)