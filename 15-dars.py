#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Jul 11 16:29:40 2026

@author: azizbek
"""

# import avto
# from avto import Avto
    
# avto1 = Avto("GM", "Gentra", "qora", 2019, 25000, 45000)
# avto2 = Avto("GM", "Malibu", "oq", 2022, 31000, 15000)


# Amaliyot

# class Shaxs:
#     __odamlar_soni = 0
    
#     def __init__(self, ismi, familiyasi, passporti, karta_raqami, balansi, tyili):
#         self.ism = ismi
#         self.familiya = familiyasi
#         self.passport = passporti
#         self.tyil = tyili
#         self.__karta_raqam = karta_raqami
#         self.__balans = balansi
#         Shaxs.__odamlar_soni += 1
        
#     def get_age(self, joriy_yil):
#         return joriy_yil - self.tyil
   
#     def set_karta_raqam(self, yangi_karta_raqami):
#         self.__karta_raqam = yangi_karta_raqami
    
#     def get_karta_raqam(self):
#         return self.__karta_raqam
    
#     def get_balans(self):
#         return self.__balans
    
#     def get_info(self):
#         info = f"{self.ism} {self.familiya}"
#         info += f"Passport: {self.passport}, {self.tyil}-yilda tug'ilgan"
#         return info
    
#     @classmethod
#     def get_odamlar_soni(cls):
#         return cls.__odamlar_soni

# class Talaba(Shaxs):
#     __talabalar_soni = 0
#     __gpalar = []
    
#     def __init__(self, ismi, familiyasi, passporti, karta_raqami, balansi, tyili, idraqami, gpasi):
#         super().__init__(ismi, familiyasi, passporti, karta_raqami, balansi, tyili)
#         self.idraqam = idraqami
#         self.bosqich = 1
#         self.__gpa = gpasi
#         Talaba.__talabalar_soni += 1
#         Talaba.__gpalar.append(self.__gpa)
    
#     def get_gpa(self):
#         return self.__gpa
    
#     def get_id(self):
#         return self.idraqam
    
#     def get_bosqich(self):
#         return self.bosqich
    
#     def get_info(self):
#         info = f"{self.ism} {self.familiya}"
#         info += f"ID-raqam: {self.get_id()}, {self.get_bosqich()}-bosqichda o'qiydi"
#         return info

#     @classmethod
#     def get_talabalar_soni(cls):
#         return cls.__talabalar_soni
    
#     @classmethod
#     def ortacha_gpa(cls):
#         return sum(cls.__gpalar) / len(cls.__gpalar)
    
# talaba1 = Talaba("Azizbek", "Safarov", "AD4244051", "491677554433", 1_221_000, 2007, "DIF000315", 4.63)
# talaba2 = Talaba("Asror", "Axmadov", "AF4235054", "3245667766", 1_000_000, 2007, "KIF000215", 4.67)

# print(Talaba.ortacha_gpa())



# Kichik takrorlash

# class User:
#     def __init__(self, name, surname, age):
#         self.name = name
#         self.surname = surname
#         self.age = age
#         self._card_number = 49160000 # protected attribute 
#         self.__card_balance = 0 # private attribute
    
#     def get_balance(self):
#         return self.__card_balance

# class Admin(User):
#     def __init__(self, name, surname, age, password):
#         super().__init__(name, surname, age)
#         self.password = password
    
#     def add_sum_to_card(self, money):
#         self.__card_balance += money
    
#     def set_card_number(self, new_number):
#         self._card_number = new_number

# user1 = User("Azizbek", "Safarov", 19)

# admin1 = Admin("Azamat", "Olimov", 21, "Az7799")
# admin1.set_card_number(4978460099)
# print(admin1._card_number)
# print(admin1.get_balance())


# Amaliyot

# class User:
#     def __init__(self, username):
#         self.username = username
#         self.__password = "default_password"
    
#     def set_password(self, new_password):
#         if len(new_password) >= 6:
#             self.__password = new_password
#         else:
#             print("Parol kamida 6ta belgidan iborat bo'lishi kerak!")
 
#     def get_password(self):
#         return self.__password
 
# user1 = User("Azizbek")
# user1.set_password("Aziz")
# user1.set_password("Azizbek25062007")
# print(user1.get_password())


# class Avto:
#     def __init__(self, modeli, probegi):
#         self.model = modeli
#         self.__probeg = probegi
    
#     def add_km(self, km):
#         if km > 0:
#             self.__probeg += km
#             print("Probeg oshdi!!!")
#         else:
#             print("Probeg manfiy yoki 0 bo'lishi mumkin emas!!!")
    
#     def get_probeg(self):
#         return self.__probeg

# avto1 = Avto("Malibu", 0)
# avto1.add_km(500)
# avto1.add_km(-500)

# print(avto1.get_probeg())


# class Hamyon:
#     def __init__(self, user_id):
#         self.user_id = user_id
#         self.__balans = 0
        
#     def hisobni_toldirish(self, summa):
#         if summa > 0:
#             self.__balans += summa
#             print(f"Hisob muvofaqayatli to'ldirildi! Joriy balans: {self.__balans} so'm")
#         else:
#             print("Hisobni manfiy summaga to'ldirib bo'lmaydi!")
    
#     def pul_yechish(self, summa):
#         if summa > 0:
#             if self.__balans >= summa:
#                 self.__balans -= summa
#                 print(f"{summa} so'm muvofaqayatli yechildi! Joriy balans: {self.__balans} so'm")
#             else:
#                 print(f"Balansda mablag' yetarli emas!!! Joriy balans: {self.__balans} so'm")
#         else:
#             print("Yechilayotgan summa musbat bo'lishi kerak!!!")

# hamyon1 = Hamyon(113)
# hamyon1.hisobni_toldirish(1000)
# hamyon1.hisobni_toldirish(-900)
# hamyon1.pul_yechish(500)
# hamyon1.pul_yechish(600)


# class Xodim:
#     def __init__(self, fishi, pin_kodi, maoshi = 0):
#         self.fish = fishi
#         self.__pin_kod = pin_kodi
#         self.__maosh = maoshi if maoshi >= 0 else 0
    
#     def get_maosh(self):
#         pin_kod = int(input("PIN kodni kiriting: "))
#         if self.__pin_kod == pin_kod:
#             print(f"{self.__maosh} so'm")
#         else:
#             print("Ruxsat berilmadi!")

# xodim1 = Xodim("Safarov Azizbek O'tkir o'g'li", 2506, 7_000_000)
# xodim2 = Xodim("Olimov Ozodbek Jamshidovich", 1444, 6_000_000)

# class Natijalar:
#     def __init__(self, talaba_idsi):
#         self.talaba_id = talaba_idsi
#         self.__ball = 0
    
#     def natijani_saqla(self, natija):
#         if 0 <= natija <= 100:
#             self.__ball = natija
#             print("Natija muvofaqayatli saqlandi!")
#         else:
#             print("Natija noto'g'ri!")

#     def get_ball(self):
#         return self.__ball

# natija1 = Natijalar(451)
# natija1.natijani_saqla(80)

# natija1._ball = 100
# print(natija1.__ball)
# print(natija_boshqa.get_ball())


# class Card:
#     def __is_age_valid(self, age):
#         return age >= 18
    
#     def __init__(self, name, surname, age):
#         if not self.__is_age_valid(age):
#             print("Sizning yoshingiz to'g'ri kelmaydi!")
#         else:
#             self.name = name
#             self.surname = surname
#             self.validation_period = 2031
#             self.__balance = 0

# card1 = Card("Azizbek", "Safarov", 19)
# print(card1.__is_age_valid(19))


# class User:
#     users_count = 0

#     def __init__(self, name, surname):
#         self.username = f"@{name}_{surname}"
#         User.users_count += 1
    
#     @classmethod
#     def set_users_count(cls, new_count):
#         cls.users_count = new_count

# user1 = User("Azizbek", "Safarov")
# user2 = User("Farrux", "Aliyev")
# print(user1.users_count)
# print(user2.users_count)

# User.set_users_count(30)

# print(user1.users_count)
# print(user2.users_count)


# Amaliyot

# class Xodim:
#     umumiy_budjet = 500_000_000
#     xodimlar_soni = 0
    
#     def __init__(self, ismi, maoshi):
#         if Xodim.umumiy_budjet < maoshi:
#             print(f"Kompaniya budjetida {ismi} ismli xodim uchun maosh yetarli emas")
#             return None
        
#         self.ism = ismi
#         self.maosh = maoshi
        
#         Xodim.umumiy_budjet -= maoshi
#         Xodim.xodimlar_soni += 1
    
#     @classmethod
#     def get_xodimlar_soni(cls):
#         return cls.xodimlar_soni

#     @classmethod
#     def get_umumiy_budjet(cls):
#         return cls.umumiy_budjet

# xodim1 = Xodim("Azizbek", 5_000_000)
# xodim2 = Xodim("Azamat", 10_000_000)

# direktor = Xodim("O'tkir", 450_000_000)
# dir_orinbosar = Xodim("Saodat", 150_000_000)

# print(Xodim.get_umumiy_budjet())
# print(Xodim.get_xodimlar_soni())


# class Mahsulot:
#     def __init__(self, nomi, narxi):
#         self.nom = nomi
#         self.narx = narxi
    
#     @classmethod
#     def dollarda_yarat(cls, nomi, dollar_qiymati):
#         kurs = 13_000
#         narxi = dollar_qiymati * kurs
#         return cls(nomi, narxi)

# mahsulot1 = Mahsulot("Flavis", 15_000)
# mahsulot2 = Mahsulot.dollarda_yarat("Ultra Pepsi", 10)


# class Oquvchi:
#     testlar_soni = 0
    
#     def __init__(self, fishi, sinfi, balli):
#         if Oquvchi.testlar_soni == 1000:
#             print("Boshqa test topshirish imkoniyati mavjud emas!")
#             return None

#         self.fish = fishi
#         self.sinf = sinfi
#         self.ball = balli
        
#         Oquvchi.testlar_soni += 1
        

# class Buyurtma:
#     cheklangan_tovarlar = [
#         {
#             "id": 156,
#             "name": "Samsung A 30 Ultra",
#             "count": 50
#         },
#         {
#             "id": 891,
#             "name": "Iphone 11 Pro max",
#             "count": 15
#         }
#     ]
#     ID = 1
    
#     def __init__(self, tovar_idsi, soni):
#         for tovar in Buyurtma.cheklangan_tovarlar:
#             if tovar["id"] == tovar_idsi:
#                 if tovar["count"] >= soni:
#                     tovar["count"] -= soni
#                 else:
#                     print("Siz sotib olmoqchi bo'lgan tovar omborda yetarli miqdorda emas!")
        
#         self.id = Buyurtma.ID
#         Buyurtma.update_id()
    
#     @classmethod
#     def update_id(cls):
#         cls.ID += 1
        

# buyurtma1 = Buyurtma(156, 49)
# buyurtma2 = Buyurtma(156, 2)


class Connect:
    history = []
    
    def __init__(self, ip):
        is_auth = False
        checked_info = Connect.check_history(ip)
        
        if checked_info["is_find"]:
            updated_info = Connect.update_history(checked_info["index"])
            if updated_info["is_update"]:
                is_auth = True
            print(updated_info["message"])
        else:
            Connect.add_to_history(ip)
            is_auth = True
        
        if is_auth:
            self.network_code = 14555667788001991
    
    
    @classmethod
    def check_history(cls, ip):
        i = 0
        for history in cls.history:
            if history["ip"] == ip:
                return {
                    "is_find": True,
                    "index": i                    
                }
            i += 1
        
        return {
            "is_find": False
        }
    
    @classmethod
    def update_history(cls, index):
        is_update = True
        
        if cls.history[index]["connect_count"] + 1 > 3:
            is_update = False
            message = "Ulanishlar soni juda ham ortib ketgani uchun bloklandi!"
        else:
            cls.history[index]["connect_count"] += 1
            message = "Muvofaqayatli ulandi!!!"
        
        return {
            "is_update": is_update,
            "message": message
        }
    
    @classmethod
    def add_to_history(cls, ip):
        cls.history.append({
            "ip": ip,
            "connect_count": 1
        })
            
connect1 = Connect("127.0.0.1:7777")
connect2 = Connect("127.0.0.1:7777")
connect3 = Connect("127.0.0.1:7777")
connect4 = Connect("127.0.0.1:7777")        