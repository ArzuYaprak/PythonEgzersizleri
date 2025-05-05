text1 = input("Enter the first text :")
text2 = input("Enter the second text :")

"""
if len(text1) % 2 == 0:
    for i in range(len(text1) // 2):
        print(text1[i],end="")
    for i in range(len(text2)):
        print(text2[i],end="")
    for i in range(len(text1) // 2, len(text1)):
        print(text1[i],end="")
        
else:
    for i in range(len(text1) // 2 + 1):
        print(text1[i],end="")
    for i in range(len(text2)):
        print(text2[i],end="")
    for i in range(len(text1) // 2 + 1, len(text1)):
        print(text1[i],end="")
        """
def merge(text1,text2):
    if len(text1) % 2 == 0:
        return text1[:len(text1) // 2] + text2 + text1[len(text1) // 2:]
    else:
        return text1[:len(text1) // 2 + 1] + text2 + text1[len(text1) // 2 + 1:]
    
    