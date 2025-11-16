#تعريف كلاس بسيط
class Book:

#تعريف داله بناء(تستدعى عند تعريف الكائن)
   def __init__(self, titel, author, year, price):
      self.titel= titel
      self.author= author
      self.year= year
      self.price= price

#داله تعرض معلومات الكتاب
   def desplay_info(self):
      print(f"titel: {self.titel}  - author:{self.author}  - year: ({self.year}) | price: ${self.price} ")

#داله لتخفيض السعر بنسبه معينة
   def discount(self, percent):
         self.price -= self.price*(percent / 100)

#انشاء ثلاثه كائنات من الكلاس
b1 = Book("Alchemist", "paolo", 1988, 50)
b2 = Book("One hundered Year", "Gabriel", 1967, 80)
b3 = Book("Da vinci's novel", "Dan Brown", 2003, 100)

#عرض المعلومات قبل الخصم 
print("Book information befor discount")
b1.desplay_info()
b2.desplay_info()
b3.desplay_info()
   
#تطبيق الخصم بنسبه %20
b1.discount(20)
b2.discount(20)
b3.discount(20)

#عرض المعلومات بعد الخصم
print("Book information after discount")
b1.desplay_info()
b1.desplay_info()
b1.desplay_info()
