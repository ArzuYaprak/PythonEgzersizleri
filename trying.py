import os
""""
new_file = os.open("new file.txt",os.O_RDWR|os.O_CREAT)
os.write(new_file,"Hello world!!".encode())#bytta dönüştürmeyi sağlar
os.close(new_file)

os.O_RDONLY   sadece okuma
os.O_WRONLY   sadece yazma
os.O_RDWR     hem okuma hem yazma
os.O_CREAT    dosya yoksa oluştur
os.O_APPEND   dosyanın sonuna ekleme yap
os.O_TRUNC    dosyayı sıfırla
"""
new_file = os.open("new file.txt",os.O_RDONLY)
lengthh = os.stat(new_file).st_size
content = os.read(new_file,lengthh)
print(content.decode())#byttan stringe dönüştürme
os.close(new_file)

#os.rename("new file.txt","new file2.txt") #dosya adını değiştirme