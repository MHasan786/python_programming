# - Takes customer name and electricity units.
# - Calculates the bill using these rates:
#   - First 100 units: Rs. 10 per unit.
#   - Next 100 units: Rs. 15 per unit.
#   - Above 200 units: Rs. 20 per unit.
# - Adds a fixed Rs. 200 service charge.
# - Displays the final bill.

customer_name = input("Enter customer name: ")
units = int(input("Enter electricity units: "))
fix_charge = 200

if units <= 100:
    bill = units * 10 + fix_charge
elif units <= 200:
    bill = (100 * 10) + ((units - 100) * 15) + fix_charge
else:
    bill = (100 * 10) + (100 * 15) + ((units - 200) * 20) + fix_charge

print("\n----- Electricity Bill -----")
print("Customer Name:", customer_name)
print("Electricity Units:", units)
print("Service Charge: Rs.", fix_charge)
print("Total Bill: Rs.", bill)
    
    