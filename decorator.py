def deco(msg1,msg2):
    def ara_katman(f):
        def wrapper(*args):
            print(msg1)
            
            f(*args)
            
            print(msg2)
            
            return wrapper
        return ara_katman
    
@deco("Merhaba","Görüşürüz")
def fonk(a,b):
    print(a+b)
    
fonk(3,5)

#Bir decorator, bir fonksiyonu argüman olarak alır ve yeni bir 
# fonksiyon döndürür. Bu işlem genellikle, mevcut bir fonksiyonun 
# çalışma mantığını değiştirmeden üzerine ek özellikler eklemek için kullanılır

import time
def measure_time(f):
    def wrapper(*args):
        start = time.time()
        print("Start time:\{}".format(start))
        
        f(*args)
        end = time.time()
        print("End time:\{}".format(end))
        
        print("Elapsed time:",end-start)
    return wrapper

@measure_time
def factorial(n):
    result = 1
    for i in range(1,n+1):
        result *= i
    print(result)
    
factorial(50000)