def alnum_count(text):
    count=0
    for ch in text:
        if ch.isalnum():
            count=count+1
    return count
print(alnum_count("Hello ! word 123 python"))