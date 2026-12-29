import secrets
uzunluk = ""
utf8 = r"""!#$%&'"()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\]^_`abcdefghijklmnopqrstuvwxyz{|}~ÇçĞğİıÖöŞşÜü¡¢£¤¥¦§¨©ª«¬®¯°±²³´µ¶·¸¹º»¼½¾¿ÀÁÂÃÄÅÆÈÉÊË """
betikk = []
betik = ""
sifrelenecek_metin = ""
uzunluk_int = 0
alphabet = "AaCcDdEeFf"
cekmeceler = {}
secilen_index = []
gecici = []
kalici = []
def menu():
  print("HELOO")
  print("1.encode")
  print("2.decode")
  print("3.exit")
  secim = input()
  if secim == "1":
    encode()
  elif secim == "2":
    decode()
  elif secim == "3":
    print("STOP")
  else:
    print("Invalid Election")
    menu()

def encode():
  global uzunluk 
  global betik
  global uzunluk_int
  global betikk
  betikk.clear()
  bayrak_encode = None
  while bayrak_encode != True:
    bayrak_encode = None 
    uzunluk = input("Lütfen uzunluk girin:")
    if not uzunluk.strip():
      print("Boş değer olamaz")
      bayrak_encode = False
    else:
      try:
        uzunluk_int = int(uzunluk)
      except ValueError:
        print(" SAYI ZORUNLUDUR")
        print("ERROR_CODE: ValueError")
        bayrak_encode = False
    
      if uzunluk_int <= 0:
         print("Değer çok düşük veya hatalı girildi")
         bayrak_encode = False
    if bayrak_encode != False:
        bayrak_encode = True
  for _ in range(uzunluk_int):
    betikk.append(secrets.choice(utf8))
  betik = "".join(betikk)
  index()
def index():
  global betikk
  global betik
  global sifrelenecek_metin
  global cekmeceler
  global secilen_index
  secilen_index.clear()
  cekmeceler.clear()
  while True:
    sifrelenecek_metin = input("Şifreleneçek metin:")
    if not sifrelenecek_metin.strip():
      print("Boş Girildi")
    else:
      break
  for harf in sifrelenecek_metin:
    bayrak_index = False
    while bayrak_index != True:
      if harf in betik:
        for i , ch in enumerate(betik):
          if ch == harf:
            cekmeceler.setdefault(harf, []).append(i)
        break
      else:
        betikk.clear()
        cekmeceler.clear()
        for _ in range(uzunluk_int):
            betikk.append(secrets.choice(utf8))
        betik = "".join(betikk)
  derle()
def derle():
  global sifrelenecek_metin
  global kalici
  global gecici
  global secilen_index
  kalici.clear()
  for harf in sifrelenecek_metin:
    n = cekmeceler[harf]
    secilen_index.append(str(secrets.choice(n)))
  for sayi in secilen_index:
    if gecici != []:
      kalici.append("".join(gecici))
      gecici.clear()
    g = sayi
    for f in g:
      gecici.append(alphabet[int(f)])
  kalici.append("".join(gecici))
  gecici.clear()
  derlenmis_cikti = ",".join(kalici)
  print(betik)
  print(derlenmis_cikti)
menu()

