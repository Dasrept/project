class Book:
    def init(self , title, author, year):
        if not isinstance(title, str) or not isinstance(author, str) or not isinstance(year, int):
            raise ValueError("Invalid argument type")
        self.title = title
        self.author = author
        self.year = year
    def get_info(self):
        return f'Book information: [{self.title}|{self.author}|{self.year}]'
book = Book("Война и мир", "Лев Толстой", 1869)
inf = book.get_info()
print(inf)

class Circle:
    def init(self,radius):
        if not isinstance(radius,int):
            raise ValueError('Invalid argument type')
        self.radius = radius
    def get_radius(self):
        return self.radius
    def set_radius(self,new_radius):
        self.radius = new_radius
Circle = Circle(5)
current_radius = Circle.get_radius()
print(f"Current radius:{current_radius}")

Circle.set_radius(10)
new_radius = Circle.get_radius()
print(f"New radius: {new_radius}")