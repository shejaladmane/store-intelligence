import pandas as pd

df = pd.read_csv("output/store_metrics.csv")

print("\nSTORE INSIGHTS")
print("----------------")

print("Maximum Footfall:", df["person_count"].max())

print("Average Footfall:",
      round(df["person_count"].mean(), 2))

busy = df[df["person_count"] >= 3]

print("High Traffic Events:",
      len(busy))