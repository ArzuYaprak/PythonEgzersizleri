from datetime import date  #bunun sayesinde her defasında datetime.date yazmaktansa date.___ yazarak işlem yapabiliriz
today = date.today() #şu anki tarihi verir
print(today)
birthday = date(2003,3,15)
print((today-birthday)/365)
print(today > birthday) #tarihi karşılaştırır sonuç True
