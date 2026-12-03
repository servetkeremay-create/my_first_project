meme_dict = {
  "LOL":"Komik bir şeye verilen cevap",
  "Cringe":"Garip ya da utandırıcı bir şey",
  "AGGRO":"Agresifleşmek/sinirlenmek",
  "Rofl":"Bir şakaya karşılık cevap",
  "Sheesh":"Onaylamamak",
  "Creepy":"Korkunç",
}

for i in range(5):
  word = input("Kelime:")
  if word in meme_dict:
    print(meme_dict[word])
  else:
    print("bulunamadı!")
