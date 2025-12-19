import random

class Library:
    def __init__(self, name):
        self.name = name
        self.readbook = 0
    def read_books(self):
        self.readbook += random.randint(5, 10)
        print("Прочитоные книги")
    def is_done(self):
            return self.readbook >= 10


class Student:
    def __init__(self, name, library):
        self.name = name
        self.energy = 50
        self.mood = 50
        self.library = library
    def go_to_library(self):
        if self.energy < 40:
            print("Немного устала после школы")
            return
        print(f"{self.name} читает в библиотеке {self.library.name}")
        self.library.read_books()
        self.energy -= 10
        self.mood += 5
    def rest(self):
        print("Отдыхает")
        self.energy += 10
        self.mood += 10

    def live_day(self):
        action = random.choice(["read", "rest"])
        if action == "read":
            self.go_to_library()
        else:
            self.rest()

library = Library("Школьная библиотека")
student = Student("Яна", library)

for day in range(1, 8):
    student.live_day()

print("Прочитано книг:", library.readbook)
print("Задание выполнено" if library.is_done() else "Задание не выполнено")

