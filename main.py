class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def speak(self):
        return f"{self.name} издаёт звук."

    def info(self):
        return f"Животное: {self.name}, возраст: {self.age} лет"

class Mammal(Animal):
    def __init__(self, name, age, has_fur=True):
        super().__init__(name, age)
        self.has_fur = has_fur

    def feed_baby(self):
        return f"{self.name} кормит детёнышей молоком."

    def info(self):
        fur_text = "есть шерсть" if self.has_fur else "без шерсти"
        return f"Млекопитающее: {self.name}, возраст: {self.age}, {fur_text}"

class Reptile(Animal):
    def __init__(self, name, age, is_poisonous=False):
        super().__init__(name, age)
        self.is_poisonous = is_poisonous

    def lay_eggs(self):
        return f"{self.name} откладывает яйца."

    def info(self):
        poison_text = "ядовитое" if self.is_poisonous else "не ядовитое"
        return f"Пресмыкающееся: {self.name}, возраст: {self.age}, {poison_text}"

dog = Mammal("Собака", 5, has_fur=True)
cat = Mammal("Кошка", 3)
snake = Reptile("Кобра", 2, is_poisonous=True)
turtle = Reptile("Черепаха", 50, is_poisonous=False)
whale = Reptile("КИТ", 50, is_poisonous=False)

print(dog.info())
print(dog.feed_baby())
print(cat.speak())

print(snake.info())
print(snake.lay_eggs())
print(turtle.speak())
print(whale.speak())
