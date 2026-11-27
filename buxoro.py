# def yigindi(a, b):
#     return a + b
# print(yigindi(5, 10))
# print(yigindi(-3, 8))
# def juft_toq(n):
#     if n % 2 == 0:
#         return "Juft"
#     else:
#         return "Toq"
# print(juft_toq(4))
# # print(juft_toq(7))
# def kvadrat(n):
#     return n ** 2
# print(kvadrat(5))
# print(kvadrat(9))
# def yosh_tekshir(yosh):
#     if yosh >= 18:
#         return "Ruxsat berildi"
#     else:
#         return "Ruxsat berilmadi"
# print(yosh_tekshir(20))
# print(yosh_tekshir(15))
# def maximum(a, b, c):
#     return max(a, b, c)
# print(maximum(3, 9, 5))
# print(maximum(12, 4, 12))
# def salom(ism):
#     return f"Salom Qalaysan, {ism}!"
# print(salom("Akbar"))
# print(salom("ZUHRA"))
# def factorial(n):
#     nat = 1
#     for i in range(1, n + 1):
#         nat *= i
#     return nat
# print(factorial(5))
# print(factorial(4))
# def tub_son(n):
#     if n < 2:
#         return False
#     for i in range(2, int(n ** 0.5) + 1):
#         if n % i == 0:
#             return False
#     return True
# # print(tub_son(7))
# print(tub_son(246))
# def raqam_yigindi(n):
#     return sum(int(digit) for digit in str(abs(n)))
# print(raqam_yigindi(1234))
# print(raqam_yigindi(508))
# def teskari(matn):
#     return matn[::-1]
# print(teskari("Python"))
# print(teskari("Salom"))
# def palindrom(soz):
#     soz = soz.lower()
#     return soz == soz[::-1]
# print(palindrom("kiyik"))
# print(palindrom("Salom"))
# def orta_qiymat(lst):
#     if not lst:
#         return 0
#     return sum(lst) / len(lst)
# print(orta_qiymat([2, 4, 6, 8]))
# print(orta_qiymat([10, 20, 30]))
# def unli_harflar(matn):
#     unlilar = "ao'uoei'iO'UOEAI"
#     count = 0
#     for harf in matn:
#         if harf.lower() in "aeio'":
#             count += 1
#     return count
# print(unli_harflar("Dasturlash"))
# # print(unli_harflar("Pythom"))
# def mukammal(n):
#     if n < 1:
#         return False
#     yigindi = 0
#     for i in range(1, n):
#         if n % i == 0:
#             yigindi += i
#     return yigindi == n
# print(mukammal(6))
# print(mukammal(28))
# print(mukammal(10))
#
# while True:
#     ishora = input("Ishorani kiriting (+, -, *, /): ")
#     son1 = float(input("1-sonni kiriting: "))
#     son2 = float(input("2-sonni kiriting: "))
#
#
# if ishora =="+":
#     print(qoshish(son1,son2))
# elif ishora=="-":
#     print(ayirish(son1,son2))
# elif ishora=="*":
#     print(kopaytirish(son1,son2))
# elif ishora=="*"
#     print(bolish(son1,son2))
# else:
#     print("ishora noto`gri")
#     davom_etish=input("toxtash uchun 'q' ni bos")
#     if davom etish=="q":
#         break
# while True:
#     ishora = input("Ishorani kiriting (+, -, *, /): ")
#     son1 = float(input("1-sonni kiriting: "))
#     son2 = float(input("2-sonni kiriting: "))
#
#     if ishora == "+":
#         print(qoshish(son1, son2))
#     elif ishora == "-":
#         print(ayirish(son1, son2))
#     elif ishora == "*":
#         print(kopaytirish(son1, son2))
#     elif ishora == "/":
#         print(bolish(son1, son2))
#     else:
#         print("ishora notogri")
#         davom_etish = input("toxtash uchun 'q' ni bos: ")
#         if davom_etish == "q":
#             break
#
# while True:
#     matn = input("hisoblash kirit bosh joy bilan: ")
#     son1, ishora, son2 = matn.split()
#     son1 = int(son1)
#     son2 = int(son2)
#
#     if ishora == "+":
#         print(qoshish(son1, son2))
#     elif ishora == "-":
#         print(ayirish(son1, son2))
#     elif ishora == "*":
#         print(kopaytirish(son1, son2))
#     elif ishora == "/":
#         print(bolish(son1, son2))
#     else:
#         print("ishora notogri")
#         davom_etish = input("toxtash uchun 'q' ni bos: ")
#         if davom_etish == "q":
#             break

class Inson():
    count=0

    def __init__(self,ismi,familiyasi,jinsi,tugilgan_yili):
        self.ismi = ismi
        self.familiyasi = familiyasi
        self.jinsi = jinsi
        self.tugilgan_yili = tugilgan_yili
        Inson.count+=1
    def __str__(self):
        return self.ismi

    def jami_odam(cls):
        return cls.count
    def toliq_ism(self):
        ismi = self.ismi.upper()
        return f"{ismi} {self.familiyasi.upper()} "



class Talaba(Inson):
    def __init__(self,ismi,familiyasi,jinsi,tugilgan_yili,kursi):
        super().__init__(ismi,familiyasi,jinsi,tugilgan_yili)
        self.kursi = kursi

    def info(self):
        return f" {self.kursi}-kurs talabasi"

talaba1=Talaba("ali","valiyev","erkak",2015,2)


class teacher(Inson):
    def __init__(self,ismi,familiyasi,jinsi,tugilgan_yili,yonalishi):
        super().__init__(ismi,familiyasi,jinsi,tugilgan_yili)
        self.yonalishi = yonalishi

    def info(self):
        return f"{self.yonalishi}-fani oqituvchusi"


teacher1=teacher("alijon","valiyev","erkak",1995,"Fizika")

# print(teacher1.info())
# print(talaba1.info())
print(teacher1.toliq_ism())
