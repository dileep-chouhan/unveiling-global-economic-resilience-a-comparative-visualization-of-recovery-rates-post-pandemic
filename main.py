import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as px
# --- 1. Synthetic Data Generation ---
np.random.seed(42) # for reproducibility
# Number of countries
num_countries = 10
# Number of data points (quarters post-pandemic)
num_quarters = 8
# Generate synthetic GDP growth data
countries = [f'Country {i+1}' for i in range(num_countries)]
quarters = [f'Q{i+1}' for i in range(num_quarters)]
gdp_growth = np.random.rand(num_countries, num_quarters) * 5 -1 # Growth between -1% and 4%
# Create DataFrame
data = {'Country': [], 'Quarter': [], 'GDP_Growth': []}
for i, country in enumerate(countries):
    for j, quarter in enumerate(quarters):
        data['Country'].append(country)
        data['Quarter'].append(quarter)
        data['GDP_Growth'].append(gdp_growth[i,j])
df = pd.DataFrame(data)
# --- 2. Data Cleaning and Analysis (Minimal in this synthetic example) ---
# (In a real-world scenario, this section would involve handling missing data, outliers, etc.)
# --- 3. Visualization using Plotly ---
fig = px.line(df, x="Quarter", y="GDP_Growth", color="Country", 
              title="Global Economic Recovery Rates Post-Pandemic",
              labels={"GDP_Growth": "GDP Growth (%)"},
              template="plotly_white")
fig.update_layout(xaxis_title="Quarter Post-Pandemic",yaxis_title="GDP Growth (%)")
# Save the plot to a file
output_filename = 'economic_recovery.png'
fig.write_image(output_filename)
print(f"Plot saved to {output_filename}")
# --- 4. (Optional)  Further Analysis and Visualization ---
#  You could add more sophisticated analysis here, such as calculating average growth rates,
#  performing statistical tests, or creating additional visualizations (e.g., bar charts, maps).