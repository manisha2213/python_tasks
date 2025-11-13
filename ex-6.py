import pandas as pd

celsius = [0, 10, 20, 30, 40]
celsius_series = pd.Series(celsius, name="Celsius")

fahrenheit_series = (celsius_series * 9/5) + 32
fahrenheit_series.name = "Fahrenheit"

print("Celsius Series:\n", celsius_series)
print("\nFahrenheit Series:\n", fahrenheit_series)


synopses:

Ex–6: Pandas Series Creation and Indexing
A Pandas Series is created using temperature data in Celsius. The same temperatures are converted to Fahrenheit and stored in another Series with matching indexes. This demonstrates data handling, conversion, and indexing using Pandas.

