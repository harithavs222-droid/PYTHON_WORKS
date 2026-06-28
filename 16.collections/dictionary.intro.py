# class dictionary

"""    
keys = return all keys
values = return all values
items = return all keys and value
"""

roman= {"I":1,"v":5,"x":10,"l":50,"c":100,"D":500,"M":1000}

print("keys")
for k in roman.keys():

    print(k)

print("values")
for v in roman.values():
    print(v)

print("key and values")

for k,v in roman.items():
    print(k,v)


# important

word="hello"

ch_count={}

for ch in word:
    if ch in ch_count:
        ch_count[ch]=+1
        
    else:
        ch_count[ch]=1
print(ch_count)

for k,v in ch_count.items():

    if v ==1:
        print(k)

