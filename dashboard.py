import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# Load dataset
df = pd.read_csv('data/sales_data.csv')

# Show columns
print(df.columns)

# Display first rows
print(df.head())

# Set theme
sns.set_style("darkgrid")
sns.set_palette("Set2")

# -----------------------------------
# 1. Box Plot
# -----------------------------------
plt.figure(figsize=(8,5))

sns.boxplot(
    x='Product',
    y='Total_Sales',
    data=df
)

plt.title('Total Sales by Product')

plt.xticks(rotation=45)

plt.savefig('visualizations/boxplot.png')

plt.close()

# -----------------------------------
# 2. Violin Plot
# -----------------------------------
plt.figure(figsize=(8,5))

sns.violinplot(
    x='Region',
    y='Total_Sales',
    data=df
)

plt.title('Sales Distribution by Region')

plt.savefig('visualizations/violinplot.png')

plt.close()

# -----------------------------------
# 3. Heatmap
# -----------------------------------
plt.figure(figsize=(10,6))

corr = df.corr(numeric_only=True)

sns.heatmap(
    corr,
    annot=True,
    cmap='coolwarm'
)

plt.title('Correlation Heatmap')

plt.savefig('visualizations/heatmap.png')

plt.close()

# -----------------------------------
# 4. Histogram
# -----------------------------------
plt.figure(figsize=(8,5))

sns.histplot(
    df['Total_Sales'],
    kde=True
)

plt.title('Total Sales Histogram')

plt.savefig('visualizations/histogram.png')

plt.close()

# -----------------------------------
# 5. Interactive Plotly Chart
# -----------------------------------
fig = px.scatter(
    df,
    x='Quantity',
    y='Total_Sales',
    color='Product',
    hover_data=['Customer_ID', 'Region']
)

fig.write_html(
    'visualizations/interactive_chart.html'
)

# -----------------------------------
# Dashboard Layout
# -----------------------------------
fig2, axes = plt.subplots(
    2,
    2,
    figsize=(14,10)
)

sns.boxplot(
    ax=axes[0,0],
    x='Product',
    y='Total_Sales',
    data=df
)

sns.violinplot(
    ax=axes[0,1],
    x='Region',
    y='Total_Sales',
    data=df
)

sns.histplot(
    ax=axes[1,0],
    data=df['Total_Sales']
)

sns.heatmap(
    corr,
    annot=True,
    cmap='Blues',
    ax=axes[1,1]
)

plt.tight_layout()

plt.savefig(
    'visualizations/dashboard.png'
)

print("Dashboard Created Successfully!")