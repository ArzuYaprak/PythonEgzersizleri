from collections import Counter
song = """Yine bana gel
Yana yana yine beni sev
Yine bana gel
Yana yana yine beni sev"""
words = song.split()
#print(words)
count = Counter(song.lower().split())
#print(count)
for word in count:
    print("{} : {} times".format(word,count[word]))