# practical script for class 1.2

client_name = "Tobi"
rate = 15000
hours = 8
is_paid = False
old_rate = rate

# Displaying the original variable values before making any changes.
print("--- Before changes ---")

print("Client:", client_name)
print("Rate per hour (₦):", rate)
print("Hours:", hours)
print("Status:", is_paid)
print("Rate id:", id(rate))
print("Backup rate id:", id(old_rate))

# Reassigning new values to rate and is_paid to demonstrate how variables can be updated.
rate = 300000
is_paid = True

# Displaying the updated variable values to compare them with the original values.
print("--- After changes ---")

print("Client:", client_name)
print("Rate per hour (₦):", rate)
print("Hours:", hours)
print("Status:", is_paid)
print("Backup rate:", old_rate)
print("Rate id:", id(rate))
print("Backup rate id:", id(old_rate))



