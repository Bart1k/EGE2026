# class Book:
#     def info(self, name, author):
#         print('My favourite book is' + " " + name + ". ""And author is" + " " + author)
# x = Book()
# x.info('The Captain Daughter', 'A. S. Pushkin')


class Purse: #кашелек
    def __init__(self, valute, name = 'Unknown'):
        self.money = 0.0
        self.valute = valute
        self.name = name

    def how_up_balance(self, howmany):
        self.money = self.money + howmany

    def info(self):
        print(self.money)
x = Purse("USD")
y = Purse("EUR", "Ramis")
x.how_up_balance(100.0)
x.info()