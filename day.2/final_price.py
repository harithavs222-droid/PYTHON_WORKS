"""item_price= 950
quantity=5
discont=8% on total price  
delivary_charge = 47
find final price"""

item_price=950
qty=5
disconut=8
delivery_charge=47
total_price=item_price*qty
discount=(8/100)*total_price
final_price=(total_price-discount)+delivery_charge
print(final_price)