import pandas as pd

df = pd.read_csv(r"C:\Users\OnatU\Downloads\shipping_rates.csv")
df['Country'] = df['Country'].str.title()

while True:
    try:
        weight = float(input("Enter weight in ounces: "))
        if weight <= 0:
            raise ValueError("Weight must be a positive number.")
    except ValueError as e:
        print(f"Invalid weight: {e}")
        continue

    country = input("Enter country name: ").strip().title()

    if country not in df['Country'].values:
        print("Shipping to that country is not supported.")
        continue

    row = df[df['Country'] == country].iloc[0]

    if weight <= 16:
        rate = row['Rate_Upto_16']
        cost = rate * weight
        print(f"Shipping to {country} is ${cost:.2f}.")

    elif weight <= 104:
        base = 16 * row['Rate_Upto_16']
        rate1 = row['Rate_17_to_104']
        cost = base + rate1 * (weight - 16)
        print(f"Shipping cost to {country}: ${cost:.2f}")

    else:
        base1 = 16 * row['Rate_Upto_16']
        base2 = (104 - 16) * row['Rate_17_to_104']
        rate3 = row['Rate_Above_104']
        cost = base1 + base2 + rate3 * (weight - 104)
        print(f"Shipping cost to {country}: ${cost:.2f}")

    choice = input("Would you like to continue? [Y/N] ").strip().lower()
    if choice != 'y':
        break
