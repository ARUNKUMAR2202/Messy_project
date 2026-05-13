import code1
import helpers2

print("=" * 35)
print("   Welcome to Messy Project App 🚀")
print("=" * 35)

x = input("Enter your name: ")
print(f"Hello, {x}! Nice to meet you 👋")

# Math operations
result = code1.add(5, 3)
print(f"\n5 + 3 = {result}")

result2 = code1.subtract(10, 4)
print(f"10 - 4 = {result2}")

# Get random data
data = helpers2.getData()
print(f"\nRandom fruit of the day: {data} 🍎")

print("\nApp finished successfully! ✅")