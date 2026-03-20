
class Book:
    def __init__(self, **kwargs):
        self.title = kwargs.get('title')
        self.author = kwargs.get('author')
        self.price = kwargs.get('price')

    # for each private member variable, create a getter and a setter
    # @property marks a function as a readable property (like a variable)
    # e.g, print(b1.price)
    @property
    def price(self):
        return self.__price
    
    @price.setter
    def price(self, value):
        if value is not None and type(value) not in (int, float):
            raise TypeError('Invalid type for price. Must be a int or float')
        
        if type(value) in (int, float):
            if value < 0 or value > 99999:
                raise ValueError('Invalid value for price. Must be between 0 and 99999')
        
        self.__price = value

    def __str__(self):
        return f'Book(title={self.title!r}, author={self.author!r}, price={self.price!r})'

    def print(self):
        # self here is the invoking object; for example, if b1.print() is called, self == b1
        print('Here is the book details: ')
        print(f'title  : {self.title}')
        print(f'author  : {self.author}')
        print(f'price  : {self.price}')
    

    

if __name__ == '__main__':

    b1 = Book(title = 'Let us c', author = 'Y Kanitkar', price = 1299)
    b2 = Book(title = 'Python crash course', author = 'Eric Mathew')
    print(b1)
    print(b2)

    print('-'*60)
    b1.print()
    b2.print()

    print('-'*60)