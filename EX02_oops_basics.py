class Book:
    def __init__(self):
        # self is the reference  to the newly constructed object
        #passed by python runtime, when a new object is created
        self.id = None
        self.title = None
        self.author = None
        print('Book instance created')
        


if __name__ == '_main_':
    b1 = Book() # new keyword doesn't exist in python
    b2 = Book()
    #possible;but we never do this
    #b.title = 'lt us c'
    #b2.name = 'Life is good'


print(f'{dir(b1)=}', '\n')
print(f'{dir(b2)=}',)