##
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

data = pd.read_csv("./data/Izmir/all_solar_data.csv")

##
data.head()


##

data.describe()

##

data.isnull().sum()

##
data = data.drop(['Year', 'Minute', 'Clearsky DHI', 'Clearsky DNI', 'Clearsky GHI', 'DHI', 'DNI'], axis=1)

##
data = data.drop(['Year', 'Month', 'Day', 'Hour', 'Minute', 'Clearsky DHI', 'Clearsky DNI', 'Clearsky GHI', 'DHI', 'DNI'], axis=1)
data = data[data['GHI'] > 0]

##

# Set Seaborn style
sns.set_style("darkgrid")

# Identify numerical columns
numerical_columns = data.select_dtypes(include=["int64", "float64"]).columns

# Plot distribution of each numerical feature
plt.figure(figsize=(14, len(numerical_columns) * 3))
for idx, feature in enumerate(numerical_columns, 1):
	plt.subplot(len(numerical_columns), 2, idx)
	sns.histplot(data[feature], kde=True)
	plt.title(f"{feature} | Skewness: {round(data[feature].skew(), 2)}")

# Adjust layout and show plots
plt.tight_layout()
plt.show()


##
import matplotlib.pyplot as plt
plt.figure(figsize=(24,200))
try:
    for i, col in enumerate(data.columns.to_list()):
        plt.subplot(10, 3, i + 1)
        plt.hist(data[col], label=col, color='blue')
        plt.legend()
        plt.title(col)
        plt.tight_layout()
except Exception as e:
    print(col,e)

##

# Assuming 'df' is your DataFrame
plt.figure(figsize=(15, 10))

# Using Seaborn to create a heatmap
sns.heatmap(data.corr(), annot=True, fmt='.2f', cmap='Pastel2', linewidths=2)

plt.title('Correlation Heatmap')
plt.show()


##

# Set the color palette
sns.set_palette("Pastel1")

# Assuming 'df' is your DataFrame
plt.figure(figsize=(10, 6))

# Using Seaborn to create a pair plot with the specified color palette
sns.pairplot(data)

plt.suptitle('Pair Plot for DataFrame')
plt.show()
