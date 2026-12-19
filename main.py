print("=== KABISA YILLARINI ANIQLASH TIZIMI ===\n")

# 1. Foydalanuvchidan yil oralig'ini olish va xatolarni tekshirish
while True:
    try:
        boshlangich_yil = int(input("Boshlang'ich yilni kiriting (masalan, 1950): "))
        tugash_yil = int(input("Tugash yilini kiriting (masalan, 2050): "))
        
        if boshlangich_yil > tugash_yil:
            print("Xatolik: Boshlang'ich yil tugash yilidan katta bo'lmasligi kerak. Qaytadan kiriting!\n")
            continue
        break
    except ValueError:
        print("Xatolik: Iltimos, faqat butun son kiriting!\n")

# 2. Natijalarni saqlash uchun bo'sh ro'yxatlar
kabisa_yillar = []
oddiy_yillar_soni = 0

# 3. Asosiy hisoblash qismi (for va if yordamida)
for yil in range(boshlangich_yil, tugash_yil + 1):
    if (yil % 4 == 0 and yil % 100 != 0) or (yil % 400 == 0):
        kabisa_yillar.append(yil)
    else:
        oddiy_yillar_soni += 1

# 4. Natijalarni chiroyli ko'rinishda ekranga chiqarish
print("\n" + "=" * 40)
print(f"NATIJALAR ({boshlangich_yil} - {tugash_yil} yillar oralig'i):")
print("=" * 40)

print(f"Jami tekshirilgan yillar: {tugash_yil - boshlangich_yil + 1} ta")
print(f"Kabisa yillari soni: {len(kabisa_yillar)} ta")
print(f"Oddiy yillar soni: {oddiy_yillar_soni} ta")

print("\nTopilgan kabisa yillari ro'yxati:")
# Yillarni har bir qatorga 10 tadan qilib chiroyli chiqarish
for indeks in range(0, len(kabisa_yillar), 10):
    qator = kabisa_yillar[indeks:indeks + 10]
    print(", ".join(map(str, qator)))

print("\nDastur muvaffaqiyatli yakunlandi!")
