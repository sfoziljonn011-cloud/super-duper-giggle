# 20.02.2026
# AKFA University degan ma'lumotlar bazasi yaratamiz va unga CRUD amallarini bajarish uchun kod yozamiz.
# class Talaba:
#     def __init__(self, ism, yosh, fakultet):
#         self.ism = ism
#         self.yosh = yosh
#         self.fakultet = fakultet
#     def info(self):
#         return f"Talaba: {self.ism}, Yosh: {self.yosh}, Fakultet: {self.fakultet}"
# class University:
#     def __init__(self , u_nomi , u_manzili):
#         self.u_nomi = u_nomi
#         self.u_manzili = u_manzili
#         self.talabalar = []
#     def create_talaba(self, ism, yosh, fakultet):
#         talaba = Talaba(ism, yosh, fakultet)
#         self.talabalar.append(talaba)
#     def update_talaba(self, u_t_ismi, u_t_yoshi, u_t_fakulteti):
# 23.02.2025
# Shablon for CRUD
# class Talaba:
#     def __init__(self,talaba_id,talaba_name,talaba_age):
#         self.talaba_id = talaba_id
#         self.talaba_name = talaba_name
#         self.talaba_age = talaba_age
#     def info(self):
#         return f"Talaba ID : {self.talaba_id}\nTalaba ismi :{self.talaba_name}\n Talaba yoshi{self.talaba_age}"
# class TalabaCrud:
#     def __init__(self,name):
#         self.name = name
#         self.talabalar = []
#     def create_student(self, talaba_id, talaba_name, talaba_age):
#         talaba = Talaba(talaba_id,talaba_name,talaba_age)
#         self.talabalar.append(talaba)
#         print("Talab muvaffaqiyatili qo'shildi")
#     def update_student(self,talaba_id,new_name = None,new_age = None):
#         for talaba in self.talabalar:
#             if talaba.talaba_id == talaba_id:
#                 if new_name:
#                     talaba.talaba_name = new_name
                
#                 if new_age:
#                     talaba.talabe_age = new_age

#                 return
#             print("Talaba muvafaqiyatli yangilandi;")
        
#     def delete_student(self,talaba_id):
#         for talaba in self.talabalar:
#             if talaba.talaba_di == talaba_id:
#                 self.talabalar.remove(talaba)

#                 print("Talaba muvaffaqiyatli o'chirildi")   
#             return
#     def read_student(self):
#         for talaba in self.talabalar:
#             print(talaba.info())

# univer = TalabaCrud("TATU")
# univer.create_student(1,"nizomiddin",15)
# univer.update_student(1,"nizomjon",20)
# univer.delete_student(1)
# univer.read_student()

# Library
# class Book:
#     def __init__(self , kitob_id , kitob_name , kitob_price):
#         self.kitob_id = kitob_id
#         self.kitob_name = kitob_name
#         self.kitob_price = kitob_price
#     def book_info(self):
#         return f"Kitob ID : {self.kitob_id}\nKitob nomi : {self.kitob_name}\nKitob narxi : {self.kitob_price}"
# class Library:
#     def __init__(self , name):
#         self.name = name
#         self.kitoblar = []
#     def create_book(self , kitob_id , kitob_name , kitob_price):
#         kitob = Book(kitob_id , kitob_name , kitob_price)
#         self.kitoblar.append(kitob)
#         print("Kitob muvaffaqiyatili qo'shildi✅")
#         return
#     def update_book(self , kitob_id , new_name = None , new_price = None):
#         for kitob in self.kitoblar:
#             if kitob.kitob_id == kitob_id:
#                 if new_name:
#                     kitob.kitob_name = new_name
#                 if new_price:
#                     kitob.kitob_price = new_price
#                 print("Kitob muvaffaqiyatili yangilandi♻️")
#                 return
#     def delete_book(self , kitob_id):
#         for kitob in self.kitoblar:
#             if kitob.kitob_id == kitob_id:
#                 self.kitoblar.remove(kitob)
#                 print("Kitob muvaffaqiyatili o'chirildi🗑️")
#                 return
#     def read_books(self):
#         for kitob in self.kitoblar:
#             print(kitob.book_info())
# kutubxona = Library("Maktab Kutubxonasi")
# kutubxona.create_book(1,"Python Dasturlash",150000)
# kutubxona.create_book(2,"Java Dasturlash",120000)
# kutubxona.update_book(1,new_price=140000)
# kutubxona.delete_book(2)
# kutubxona.read_books()
# 1
# class Calculator:
#     def __init__(self):
#         pass
#     def add(self, a, b):
#         return a + b
#     def subtract(self, a, b):
#         return a - b
#     def multiply(self, a, b):
#         return a * b
#     def divide(self, a, b):
#         if b != 0:
#             return a / b
#         else:
#             return "Nolga bo'lib bo'lmaydi!"
#     def percentage(self, a, b):
#         return (a / 100) * b
#     def power(self, a, b):
#         return a ** b
#     def square_root(self, a):
#         if a >= 0:
#             return a ** 0.5
#         else:
#             return "Manfiy sonning ildizi olinmaydi!"
# calculator = Calculator()
# num1 = float(input("Birinchi sonni kiriting: "))
# num2 = float(input("Ikkinchi sonni kiriting: "))
# operation = input("Amalni tanlang (qo'shish, ayirish, ko'paytirish, bo'lish, foiz, daraja, ildiz): ")
# if operation == "qo'shish":
#     result = calculator.add(num1, num2)
# elif operation == "ayirish":
#     result = calculator.subtract(num1, num2)
# elif operation == "ko'paytirish":
#     result = calculator.multiply(num1, num2)
# elif operation == "bo'lish":
#     result = calculator.divide(num1, num2)
# elif operation == "foiz":
#     result = calculator.percentage(num1, num2)
# elif operation == "daraja":
#     result = calculator.power(num1, num2)
# elif operation == "ildiz":
#     result = calculator.square_root(num1)
# else:
#     result = "Noto'g'ri amal tanlandi!"
# print(f"Natija: {result}")
# 2
# class Tortburchak:
#     def __init__(self , eni , boyi):
#         self.eni = eni
#         self.boyi = boyi
#     def perimetr(self):
#         return 2 * (self.eni + self.boyi)
#     def yuzasi(self):
#         return self.eni * self.boyi
# input_eni = float(input("Tortburchakning enini kiriting: "))
# input_boyi = float(input("Tortburchakning boyini kiriting: "))
# tortburchak = Tortburchak(input_eni, input_boyi)
# print(f"Tortburchakning perimetri: {tortburchak.perimetr()}")
# print(f"Tortburchakning yuzasi: {tortburchak.yuzasi()}")
# 3
# O'ratcha bahoni yaxlitlash faqat manashu kodga oxshatib yoz
# class Talaba:
#     def __init__(self, ism, guruhi):
#         self.ism = ism
#         self.guruhi = guruhi
#         self.baholar = []
#     def baho_qoshish(self, baho):
#         self.baholar.append(baho)
#     def ortacha_baho(self):
#         if len(self.baholar) > 0:
#             return sum(self.baholar) / len(self.baholar)
#         else:
#             return 0
#     def hisobot(self):
#         return f"Talaba: {self.ism}, Guruhi: {self.guruhi}, Baholari: {self.baholar}, O'rtacha Baho: {self.ortacha_baho()}"
# talaba1 = Talaba("Ali", "A-1")
# talaba1.baho_qoshish(85)
# talaba1.baho_qoshish(90)
# talaba1.baho_qoshish(78)
# print(talaba1.hisobot())
# class Talaba:
#     def __init__(self, ism, guruhi):
#         self.ism = ism
#         self.guruhi = guruhi
#         self.baholar = []
#     def baho_qoshish(self, baho):
#         self.baholar.append(baho)
#     def ortacha_baho(self):
#         if len(self.baholar) > 0:
#             return round(sum(self.baholar) / len(self.baholar), 2)
#         else:
#             return 0
#     def hisobot(self):
#         return f"Talaba: {self.ism}, Guruhi: {self.guruhi}, Baholari: {self.baholar}, O'rtacha Baho: {self.ortacha_baho()}"
# talaba1 = Talaba("Ali", "A-1")
# talaba1.baho_qoshish(85)    
# talaba1.baho_qoshish(90)
# talaba1.baho_qoshish(78)
# print(talaba1.hisobot())
# 25.03,2026

# import psycopg2
# ulanish = psycopg2.connect(
#     host = "localhost",
#     dbname = "postgres",
#     user = "postgres",
#     password = "vorislar2026"
# )
# ulanish.autocommit = True
# ulash = ulanish.cursor()

# ulash.execute("CREATE DATABASE vorislar")
# print("Database yaratildi")

# vs code orqali database bilan ishlash uchunb psycopg2 dan foydalaniladi uni yuklash "pip install psycopg2"
# import psycopg2
# conn = psycopg2.connect(
#     host = "localhost",
#     database = "Shifoxona",
#     user = "postgres",
#     password = "vorislar2026" 
# ) 
# cur = conn.cursor()
# # ma'lumotlarni ko'rish
# cur.execute(
#     "SELECT * FROM doktor"

# ) 
# ustunlar = cur.fetchall()
# conn.commit()
# for ustun in ustunlar:
#     print(ustun)
# # Ma'lumot qo'shish
# cur.execute(
#     "INSERT INTO doktor (picture,name,age) VALUES ('s','salim',14)"
# )
# conn.commit()
# ///////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# vs code orqali database yaratish 

# from db import *
# ulash.execute("CREATE DATABASE vorislar")

# ulash.execute(
#     """
#     CREATE TABLE Columns(
#         id SERIAL,
#         name VARCHAR(100),
#         age INTEGER,
#         email VARCHAR(100),
#         phone INTEGER
#     )
#  """
# )



# ulash.execute(
#     "INSERT INTO Columns (name,age,email,phone) VALUES ('Nizomjon',15,'nizomiddinozodov732@gmail.com',941163038)"
# )
# print("Malumot qo'shildi")

# ulash.execute(
#     "SELECT * FROM foydalanuvchilar"   
# )
# ustunlar = ulash.fetchall()
# ulanish.commit()
# for ustun in ustunlar:
#     print(ustun)


# import psycopg2
# def db_connect():
#     ulanish = psycopg2.connect(
#         host = "localhost", 
#         database = "library",
#         user = "postgres",
#         password = "vorislar2026"
#     )
#     return ulanish
