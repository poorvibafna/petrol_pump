fuel_type = input("enter the fuel type:")
quantity = float(input("enter the quantity in litres:"))
price_per_litre =float(input("enter the price:"))
if quantity<=0:
  return "invalid quantity"
else:
  return "enter valid quantity"

total = quantity * price_per_litre

print("fuel type:" fuel_type)
print("quantity in litres:", quantity,"litres")
print("total amount:Rs",total)
