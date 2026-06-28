def alphabet_count(text):
    count=0
    for ch in text:
        if ch.isalpha():
            count=count+1
    return count
print(alphabet_count("alphabet"))