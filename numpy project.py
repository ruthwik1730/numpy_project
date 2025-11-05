import numpy as np
temperatures = np.random.uniform(20, 40, 30)

print("Daily Temperatures (Celcius):")
print(np.round(temperatures, 2))
average_temp = np.mean(temperatures)

print(f"\n Average Temperature: {average_temp:.2f} Celcius")
hotest_days = temperatures > average_temp
num_hot_days = np.sum(hotest_days)
print(f" Days hotter than average: {num_hot_days} days")

max_temp = np.max(temperatures)
max_day = np.argmax(temperatures) + 1  
print(f" Highest Temperature: {max_temp:.2f} Celsius (Day {max_day})")

min_temp = np.min(temperatures)
min_day = np.argmin(temperatures) + 1
print(f"  Lowest Temperature: {min_temp:.2f} Celsius (Day {min_day})")

print("\n Days hotter than average:")
print(np.where(hotest_days)[0] + 1)  
