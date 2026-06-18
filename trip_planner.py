destination = input("Enter your destination: ")
distance = float(input("Enter the distance to your destination in miles: "))
fuel_efficiency = float(input("Enter your vehicle's fuel efficiency in miles per gallon: "))
gas_price = float(input("Enter the current price of gas per gallon: "))
nights = int(input("Enter the number of nights you will stay: "))
hotel_cost_per_night = float(input("Enter the cost of the hotel per night: "))
daily_food_budget = float(input("Enter your daily food budget: "))

#Calculations
gallons_needed = distance / fuel_efficiency
gas_cost = gallons_needed * gas_price
hotel_cost = nights * hotel_cost_per_night
food_cost = (nights + 1) * daily_food_budget
grand_total = gas_cost + hotel_cost + food_cost

print(f"=== Road Trip Budget ===")
print(f"\nDestination: {destination}")
print(f"Distance: {distance} miles\n")

print(f"--- Cost Breakdown ---")
print(f"Gas ({gallons_needed:.2f} gal @ ${gas_price:.2f}/gal): ${gas_cost:.2f}")    
print(f"Hotel ({nights} nights @ ${hotel_cost_per_night:.2f}/night): ${hotel_cost:.2f}")
print(f"Food ({nights + 1} days @ ${daily_food_budget:.2f}/day): ${food_cost:.2f}")    
print(f"-" * 30)
print(f"Estimated Total: ${grand_total:.2f}")