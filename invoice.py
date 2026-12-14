import math

hours_worked = 4
rate = 5000
discount_percent = 10
vat_percent = 7.5

# round up the hours worked
billed_hours = math.ceil(hours_worked)

# // floor division to get full 8 hours
work_days = billed_hours // 8

# this gets the remainder from whole hours worked
extra_hour = billed_hours % 8

# this multiplies the rates per the hours worked
subtotal = billed_hours * rate

# this arrives at the discount 
discount = subtotal * discount_percent / 100
discount_applied = subtotal - discount
vat = discount_applied * vat_percent / 100
total = discount_applied + vat

print("===== INVOICE =====")
print("Hours worked: " + str(hours_worked))
print("Billed hours: " + str(billed_hours))
print("Full 8-hour days: " + str(work_days))
print("Extra hours: " + str(extra_hour))
print("Rate per hour: " + str(rate))
print("Subtotal: " + str(subtotal))
print("Discount percent: " + str(discount_percent))
print("Discount: " + "₦" + str(discount))
print("After discount: " + "₦" + str(discount_applied))
print("VAT (7.5%): " + "₦" + str(round(vat, 2)))
print("TOTAL: " + "₦" + str(round(total, 2)))

