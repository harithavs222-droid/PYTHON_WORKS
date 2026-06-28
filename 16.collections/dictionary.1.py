emoloyee={"id":100,"name":"jhon","department":"qa","salary":120000}
print(emoloyee["salary"])


product={"id":20,"title":"lexi","price":5,"cateogary":"stationary"}
print(product["price"])
print(product["cateogary"])

print("=====================================================================")
for k in product:
    print(k,product[k])

print("=========================================================")

product["price"]=10 #update
print(product)

product["brand"]="apple" #add
print(product)

print("===================================")

trip={"anal":2000,
      "aravind":1000,
      "aswin":2500,
      "jithish":750
}

trip["rohan"]=500 #add a new key value pair
trip["anal"]+=1000 #update

for k in trip:
    print(k,trip[k])

total=0
for k in trip:
    v = trip[k]
    total=total+v
print("total expensess",total)