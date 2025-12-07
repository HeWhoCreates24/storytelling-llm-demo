import pandas as pd
import matplotlib.pyplot as plt

# Dataset
data = {
    'Quarter': ['Q1', 'Q2', 'Q3', 'Q4'],
    'Turnover_Ratio': [6.06, 7.31, 10.02, 5.95]
}

# Load data
df = pd.DataFrame(data)

# Calculate average
average_turnover = df['Turnover_Ratio'].mean()
print(f"Average Inventory Turnover Ratio: {average_turnover:.2f}")

# Target
target = 8

# Analyze quarterly trends relative to benchmark
df['Gap'] = df['Turnover_Ratio'] - target
df['Status'] = df['Gap'].apply(lambda x: 'Above' if x > 0 else 'Below')

print("\nQuarterly Analysis:")
print(df)

# Quantify gaps
print("\nGaps to Target:")
for index, row in df.iterrows():
    print(f"{row['Quarter']}: {row['Gap']:.2f}")

overall_gap = average_turnover - target
print(f"\nOverall Gap: {overall_gap:.2f}")

# Visualization
plt.figure(figsize=(10, 6))
colors = ['red' if x < target else 'green' for x in df['Turnover_Ratio']]
plt.bar(df['Quarter'], df['Turnover_Ratio'], color=colors)
plt.axhline(y=target, color='blue', linestyle='--', label=f'Target ({target})')
plt.axhline(y=average_turnover, color='orange', linestyle='-.', label=f'Average ({average_turnover:.2f})')

plt.title('2024 Quarterly Inventory Turnover Ratios vs Target')
plt.xlabel('Quarter')
plt.ylabel('Turnover Ratio')
plt.legend()
plt.grid(axis='y', linestyle='--', alpha=0.7)

# Save plot
plt.savefig('inventory_turnover_2024.png')
print("\nVisualization saved as 'inventory_turnover_2024.png'")
#dataanalysis