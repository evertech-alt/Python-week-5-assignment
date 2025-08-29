class Book:
    category = "Literature"

    def __init__(self,title,pages,author):
        self.title = title
        self.pages = pages
        self.author = author
        self.__available = True

    def describe(self):
        print(f"'{self.title}' by {self.author} has {self.pages} pages")

    def borrow(self):
        if self.__available:
            self.__available = True
            print(f"You have successfuly borrowed '{self.title}'")
        else:
            print(f"'{self.title}' is already borrowed")
    def return_book(self):
        if not self.__available:
            self.__available = True
            print(f"You have returned '{self.title}'")
        else:
            print(f"'{self.title}' was not borrowed")
    
    def check_availability(self):
        status = "available" if self.__available else "unavailable"
        print(f"'{self.title}' is currently {status}")


    #inheritance
class DigitalBook(Book):
    def __init__(self, title, pages, author,filesize):
        super().__init__(title, pages, author)

        self.filesize = filesize

    def download(self):
        print(f"Downloading '{self.title}' which has {self.filesize}MB")

#polymorphism
    def describe(self):
        print(f"'{self.title}' by {self.author} with {self.pages} pages (Digital Copy, {self.filesize}MB)")

#objects creating
book1 = Book("Blossoms of the Savanah",504,"Juma Kilonzo")
ebook1 = DigitalBook("Chozi La Heri", 200,"Mwenda Tezi",20)

#methods
book1.describe()
book1.borrow()
book1.check_availability()
book1.return_book()

ebook1.describe()
ebook1.download()

#ACTIVITY 2
class Vehicle:
    def move(self):
        print("The vehicle is moving")

class Car(Vehicle):
    def move(self):
        print("The Car is driving on the road")
    
class Plane(Vehicle):
    def move(self):
        print("The airplane is flying in the sky")

class Boat(Vehicle):
    def move(self):
        print("The boat is sailing on water")

car = Car()
plane = Plane()
boat = Boat()

vehicles = [car,plane,boat]
for v in vehicles:
    v.move()
