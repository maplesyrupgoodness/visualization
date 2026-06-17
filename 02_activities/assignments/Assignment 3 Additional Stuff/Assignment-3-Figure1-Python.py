#import 
import pandas as pd
import matplotlib.pyplot as plt

# 1. Load data and filter for bed-based shelters 
df = pd.read_csv("/Users/jerrychen/Desktop/visualization/02_activities/assignments/Assignment 3 Additional Stuff/daily-shelter-overnight-service-occupancy-capacity-2025.csv")
df = df[df["CAPACITY_TYPE"] == "Bed Based Capacity"]

# 2. Average the amount of city-wide total beds and people per month  
df["Date"] = pd.to_datetime(df["OCCUPANCY_DATE"])
daily = df.groupby("Date")[["CAPACITY_ACTUAL_BED", "SERVICE_USER_COUNT"]].sum()
monthly = daily.groupby(daily.index.month).mean()

# 3. Plot 
plt.figure(figsize=(10, 5))
plt.plot(monthly.index, monthly["CAPACITY_ACTUAL_BED"], marker="o", label="Beds available")
plt.plot(monthly.index, monthly["SERVICE_USER_COUNT"], marker="o", label="People sheltered")
plt.title("Toronto shelters with bed: average count vs people per month )")
plt.xlabel("Month")
plt.ylabel("Average beds per night")
plt.xticks(range(1, 13))
plt.legend()
plt.tight_layout()
plt.savefig("/Users/jerrychen/Desktop/visualization/02_activities/assignments/Assignment 3 Additional Stuff/Assignment3-Figure1.png", dpi=200)
print("Saved Assignment3-Figure1.png")

#python "/Users/jerrychen/Desktop/visualization/02_activities/assignments/Assignment 3 Additional Stuff/Assignment-3-Figure1-Python.py"