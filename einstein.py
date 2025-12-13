# Prompt the user for mass as an integer (in kilograms)
m = int(input("Enter mass in kg: "))

# Initialize the constant C, representing speed of light 
C = 300_000_000

# Calculate the formula 𝐸 = 𝑚⁢𝑐^2 with f-string format statement
# 𝐸 represents energy (measured in Joules)
print(f"E = {(m * C ** 2):,} jouls")