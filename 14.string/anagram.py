word1="listen"
word2="silent"
anagram=True
for ch in word1:
    if word1.count(ch)!=word2.count(ch):
        anagram=False
print(anagram)


word1="fired"
word2="fried"
anagram=True
for ch in word1:
    if ch.count(ch)!=word2.count(ch):
        anagram=False
        break
print(anagram)