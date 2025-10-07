sayi1=float(input("Lütfen ilk sayiyi giriniz: "))
sayi2=float(input("Lütfen ikinci sayiyi giriniz: "))

islem=input("İşlem (+,-,*,/) : ")

if islem== '+':
    sonuc=sayi1+sayi2
elif islem== '-':
    sonuc=sayi1-sayi2
elif islem== '*':
    sonuc=sayi1*sayi2
elif islem== '/':
    
    if sayi2 !=0:
        sonuc=sayi1/sayi2
    else:
        sonuc="Hata sıfıra bölününemez."
else:
    sonuc="Geçersiz işlem."
    
print("Sonuç:",sonuc)