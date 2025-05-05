text = input("Enter the text :")
if(len(text) < 3):
    print("empty string")
else:
    print(text[:3] + text[-3:])
    
    
###############    
    
num1 = input("Enter a number :")
num2 = input("Enter a number :")

if num1.isnumeric() and num2.isnumeric():
    a = int(num1) + int(num2)

print(a)

####################

def counter(name,area):
    totalWordsLandmass = 148940000
    oran = (area/totalWordsLandmass)*100
    print(f"{name}'s area on the Earth {oran:.4f}%")


counter("Turkey",15000000)


############################

word = input("Enter the message: ").lower()  # Kelimeyi küçük harfe çevirerek başla

for i in range(len(word)):  # Kelimenin uzunluğu kadar döngü
    new_word = ""  # Yeni kelimeyi oluşturmak için boş string başlat
    for j in range(len(word)):  # Tek tek harflere bak
        if i == j:  # Eğer mevcut harf, büyük harf olması gereken harfse
            new_word += word[j].upper()
        else:
            new_word += word[j].lower()
    print(new_word)  # Her döngüde yeni kelimeyi yazdır

##########################3
message = input("Enter message : ")
dic_1 = {}
for i in range(len(message)):
    dic_1[i] = message[i]
    
print(dic_1)

##############################
message = input("Enter a number : ")
repeat = ""
result = ""

for char in message:
    if char in repeat:
        result+="?"
    else:
        result+= char
        repeat += char
        
print(result)
    
########################


def sorting(a,b):
    
    if a > b :
        for i in range(a,b-1,-1):       
            print(i,end=",")           
            
    else:
        
        for i in range(a,b+ 1):
             print(i,end=",") 
            
            
sorting(26,20)
    
##cümledeeki kelimeleri tersten yazdırma
text = input("Enter text : ")
liste = []
world = ""
for i in range(len(text)):
    if text[i] == " " :
        if world:
            
            liste.append(world)
            world = ""
    else:
        world += text[i]

if world:
    liste.append(world)
    
liste.reverse()  
print(liste)

###listelerdeki harflerin kelimede olup oladığı
message = list(input("Enter a word: "))  
thick = ["a", "o", "u", "ı"]
thin = ["e", "i", "ü", "ö"]

has_thick = any(letter in message for letter in thick)
has_thin = any(letter in message for letter in thin)

if has_thick and not has_thin:
    print("Obeys vowel harmony")
elif has_thin and not has_thick:
    print("Obeys diphthong harmony")
else:
    print("Against harmonization")


#############################
def separation(num1):
    digit = 0
    num2 = []
    liste = []
    while(num1 > 0):
        remaining = num1 % 10
        num2.append(remaining)
        num1 = num1 // 10
        digit += 1
    for i in range(digit):
        liste.append(10**i*num2[i])
    liste.reverse()
    print(liste) 
            
separation(325)
#OUTPUT : [300, 20, 5]


#####prime numbers
num = int(input("Enter a number: "))

if num < 2:
    print("Invalid input")
elif num == 2: 
    print("2 is a prime number")
else:
    state = 0
    for i in range(2, num // 2 + 1):
        if num % i == 0:
            state = 1  
            break

    if state == 1:
        print(f"{num} is not a prime number")
    else:
        print(f"{num} is a prime number")  

########bir harften kaç defa geçtiği
def counter(text: str):
    char = set()
    for i in text:
        char.add(i)
    for i in char:
        print(f"{i}: {text.count(i)}",end =",")
        
counter("haydi gel haydi")
    
##tek sayıları sıralar çift sayılara dokunmaz
liste = [5, 8, 6, 3, 4]

tek_sayilar = sorted([i for i in liste if i % 2 == 1])


index = 0
for i in range(len(liste)):
    if liste[i] % 2 == 1:  
        liste[i] = tek_sayilar[index]  
        index += 1

print(liste)

    

