#১. Class ও Object
#Class হলো ছাঁচ, Object হলো ছাঁচ থেকে বানানো আসল জিনিস।
class Student:
    pass

s1 = Student()
#কোথায় লাগে: প্রজেক্টের প্রতিটা "জিনিস" (ইউজার, প্রোডাক্ট, অর্ডার) একটা class।

#২. Attribute
#Object-এর তথ্য।
s1.name = "Rahim"
print(s1.name)
#কোথায় লাগে: ইউজারের নাম, ইমেইল, প্রোডাক্টের দাম রাখতে।

#৩. Method
#Class-এর ভেতরের ফাংশন, অর্থাৎ object-এর কাজ।
class Student:
    def hello(self):
        print("Hello!")

Student().hello()
#কোথায় লাগে: order.cancel(), user.login()।

#৪. self
#Method-এর ভেতরে "এই object নিজে" বোঝায়। Method ডাকলে পাইথন নিজে থেকে object-টা self হিসেবে পাঠায়।
class Student:
    def show(self):
        print(self.name)

s = Student()
s.name = "Rahim"
s.show()   # Rahim
#কোথায় লাগে: method-এর ভেতরে নিজের তথ্য পড়তে বা বদলাতে।

#৫. __init__
#Object বানানোর মুহূর্তে নিজে থেকে চলে, তথ্য বসানোর জন্য (constructor)।
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

s = Student("Rahim", 85)
print(s.name)   # Rahim
#কোথায় লাগে: প্রায় প্রতিটা class-এ। বারবার s.name = ... লেখা লাগে না।

#৬. Instance variable বনাম Class variable
#Instance variable: প্রতি object-এর নিজস্ব (self.name)
#Class variable: সব object-এর শেয়ার করা
class Student:
    school = "ABC School"        # সবার জন্য এক
    def __init__(self, name):
        self.name = name         # প্রত্যেকের আলাদা
#কোথায় লাগে: সবার জন্য এক সেটিং (যেমন ট্যাক্স রেট) বনাম আলাদা তথ্য।


#৭. Encapsulation
#তথ্য লুকিয়ে রাখা, যাতে যে কেউ ভুলভাবে বদলাতে না পারে।
class Account:
    def __init__(self, balance):
        self.__balance = balance      # private (দুই আন্ডারস্কোর)

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    @property
    def balance(self):                # শুধু পড়া যায়
        return self.__balance

a = Account(100)
a.deposit(50)
print(a.balance)   # 150
#নিয়ম: name = public, _name = "ভেতরের, ধরো না" (ইঙ্গিত), __name = private।
#কোথায় লাগে: ব্যাংক ব্যালেন্স, পাসওয়ার্ড, যেকোনো সংবেদনশীল তথ্য।

#৮. Inheritance
#এক class আরেক class-এর গুণ পায়। Parent-এ একবার লিখলে child-এ আবার লিখতে হয় না।
class Animal:
    def __init__(self, name):
        self.name = name
    def eat(self):
        print(self.name, "খাচ্ছে")

class Dog(Animal):                     # Dog, Animal-এর child
    def __init__(self, name, breed):
        super().__init__(name)         # parent-এর __init__ ডাকো
        self.breed = breed
    def eat(self):                     # overriding: নিজের মতো বদলানো
        print(self.name, "হাড় খাচ্ছে")

Dog("Tommy", "Lab").eat()   # Tommy হাড় খাচ্ছে
#super() = parent-কে ডাকা
#Overriding = child-এ একই নামের method নতুনভাবে লেখা
#Multiple inheritance আর MRO পরে, এখন দরকার নেই
#কোথায় লাগে: Admin ও Customer দুটোই User-এর child।

#৯. Polymorphism
#একই নামের method, ভিন্ন object-এ ভিন্ন আচরণ।
class Cat:
    def speak(self): print("মিউ")
class Dog:
    def speak(self): print("ঘেউ")

for animal in [Cat(), Dog()]:
    animal.speak()    # একই কোড, ভিন্ন ফল
#কোথায় লাগে: payment.pay() একই, কিন্তু bKash, কার্ড, নগদে ভেতরের কাজ আলাদা।

#১০. Abstraction
#জটিল ভেতরের কাজ লুকিয়ে শুধু দরকারি অংশ দেখানো। পাইথনে abc দিয়ে "নিয়ম" বানানো হয়: child-কে এই method লিখতেই হবে।
from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

class Bkash(Payment):
    def pay(self, amount):
        print(f"bKash-এ {amount} টাকা পাঠানো হলো")

Bkash().pay(500)
# Payment() সরাসরি বানালে error, কারণ এটা শুধু নিয়মের কাঠামো
#কোথায় লাগে: টিম প্রজেক্টে সবার জন্য একই কাঠামো ঠিক করতে।

#গ. পাইথনের বিশেষ অংশ
#১১. Special (dunder) method
#দুই আন্ডারস্কোরে ঘেরা বিশেষ method, পাইথন নিজে সময়মতো ডাকে।
class Student:
    def __init__(self, name):
        self.name = name
    def __str__(self):             # print() করলে যা দেখাবে
        return f"Student: {self.name}"
    def __len__(self):             # len() করলে
        return len(self.name)

s = Student("Rahim")
print(s)         # Student: Rahim
print(len(s))    # 5
#__str__ না থাকলে print করলে অদ্ভুত ঠিকানা দেখায়। এটা সবচেয়ে বেশি লাগে।

#১২. Operator overloading
#নিজের object-এ +, == চালানো।
class Money:
    def __init__(self, amount):
        self.amount = amount
    def __add__(self, other):
        return Money(self.amount + other.amount)
    def __eq__(self, other):
        return self.amount == other.amount

m = Money(100) + Money(50)
print(m.amount)   # 150
#কোথায় লাগে: Vector, Money, Fraction জাতীয় class-এ।

#১৩. @classmethod ও @staticmethod
#classmethod: object ছাড়া class-এর স্তরে কাজ করে (cls পায়)
#staticmethod: class-এর ভেতরে থাকা সাধারণ ফাংশন (self/cls কিছুই পায় না)
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    @classmethod
    def from_string(cls, text):        # "Rahim-85" থেকে object বানায়
        name, marks = text.split("-")
        return cls(name, int(marks))

    @staticmethod
    def is_pass(marks):
        return marks >= 40

s = Student.from_string("Rahim-85")
print(Student.is_pass(s.marks))   # True
#কোথায় লাগে: ফাইল বা ডেটাবেস থেকে object বানাতে।

#১৪. Composition
#এক object-এর ভেতরে আরেক object। সম্পর্ক "has-a" (আছে), আর inheritance হলো "is-a" (হয়)।
class Engine:
    def start(self): print("ইঞ্জিন চালু")

class Car:
    def __init__(self):
        self.engine = Engine()     # Car-এর engine আছে
    def start(self):
        self.engine.start()

Car().start()
#Car একটা Engine নয়, Car-এর Engine আছে। তাই এখানে inheritance ভুল, composition ঠিক।
#কোথায় লাগে: Order-এর ভেতরে Customer ও Product। সবচেয়ে বেশি ব্যবহৃত নকশা।

#ঘ. আধুনিক ও ঐচ্ছিক
#১৫. dataclass
#শুধু তথ্য রাখার class কম কোডে বানানো। __init__, __str__ নিজে তৈরি হয়ে যায়।
from dataclasses import dataclass

@dataclass
class Student:
    name: str
    marks: int

s = Student("Rahim", 85)
print(s)    # Student(name='Rahim', marks=85)
#কোথায় লাগে: কনফিগ, API-র ডেটা, ছোট ডেটা-প্যাকেট।

#১৬. Custom exception
#নিজের error-এর নাম দেওয়া।
class InsufficientBalance(Exception):
    pass

def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientBalance("ব্যালেন্স কম")
    return balance - amount

try:
    withdraw(100, 500)
except InsufficientBalance as e:
    print(e)    # ব্যালেন্স কম
#কোথায় লাগে: বড় প্রজেক্টে error আলাদাভাবে ধরতে।