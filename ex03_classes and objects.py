from my_utils import line

class Book:
    def __init__(self):
        self.title = 'Let us C'
        self.author = 'Preethi'
        self.price = 350
    #one of the magic functions of an oject
    #automatically called when an object is treated as str
    #e.g, print(b1)
    def __str__(self):
        return f'Book(title={self.title!r}, author={self.author!r},price={self.price!r})'


if __name__ == '__main__' :
    line()
    b1 = Book()
    b2 = Book()
    print(b1)
    print(b2)
    line()
    
    print(f'{dir(b1) = }')
    print(f'{b1 = }, {id(b1) = }')
    print(f'{b2 = }, {id(b2) = }')
    line()
    