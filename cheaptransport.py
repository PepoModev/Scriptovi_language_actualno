
n =int(input("n km ="))
period = input("Night or day")

if period == "day":
  price_taxi = 0.70 + n * 0.79
else:
  price_taxi = 0.70 + n * 0.90
if n >= 20
  price_bus =  n * 0.09
else:
  price_bus =  float('inf')
if n >= 100:
    price_train =  n * 0.06
else:
    price_train =  float('inf')
if price_taxi < price_bus and price_taxi < price_train:
  print("Cheapest taxi -", price_taxi)
elif price_bus < price_taxi and price_bus < price_train:
  print("Cheapest bus -", price_bus)
else price_train < price_bus and price_train < price_taxi:
  print("Cheapest train -", price_train)
  

