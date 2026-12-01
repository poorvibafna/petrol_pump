fuel_type = input("enter the fuel type:")
quantity = float(input("enter the quantity in litres:"))
price_per_litre =float(input("enter the price:"))
if fuel_type == "petrol":
  print("20%,ethonal added to petrol",quantity * 0.2,"litres")
  if fuel_type == "diesel":
    print("no changes made ")

total = quantity * price_per_litre

print("--fuel details--")
print("----")
print("fuel type:", fuel_type)
print("quantity in litres:", quantity,"litres")
print("total amount:Rs",total)
print("----")
print("this is github")
