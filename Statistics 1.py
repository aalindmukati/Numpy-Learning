import numpy as np
import pandas as pd 
import seaborn as sns
import matplotlib.pyplot as plt

sns.set_theme(style='whitegrid')

df = sns.load_dataset('tips')

# ? print(df.tail())  df.head() print first 5 elements df.tail() prints last 5 elements

# ? print(df.info())  used to print info

col = df['total_bill']

mean_val = np.mean(col)
median_val = np.median(col)
mode_val = col.mode()[0]

# ? print(mean_val)
# ? print(median_val)
# ? print(mode_val)


# ! sns.histplot(col,kde=True,color='b') # right skew distribution
# !plt.axvline(median_val,color='green',linestyle='-',label=f'Median {median_val:.2f}')
# ! plt.legend()
# ! plt.axvline(mean_val,color='red',linestyle='-',label=f'Mean {mean_val:.2f}')
# ! plt.show()

# ! Spread tells us how scatter teh data is around the center

# ! data_range = col.max() - col.min()

# ! std_deviation = np.std(col) # tells us how scattered the data is in the exact middle

# ! variance = np.var(col)

# ! Q1 = np.percentile(col,25)
# ! Q2 = np.percentile(col,23)
# ! iqr = Q3=Q1 #iqr mean Inter Quartile Range meaning tells us how scattered the data is in the middle of the chunk 


# ! print(f'data_range {data_range:.2f}')
# ! print(f'variance {variance:.2f}')
# ! print(f'std_deviation {std_deviation:.2f}')
# ! print(f'iqr {iqr:.2f}')


# print(df.describe()) used to get the df info

jj = plt.subplots(figsize=(15,6))

# first plot
# ! plt.subplot(1,2,1)
# ! sns.histplot(df['tip'],kde=True,color='red')
# ! plt.title(f"Distribution of tips (skew){df['tip'].skew():.2f}")

# #second plot 
# ! plt.subplot(1,2,2)
# ! sns.histplot(df['total_bill'],kde=True,color='blue')
# ! plt.title(f"Distribution of bill (skew){df['tip'].skew():.2f}")

# plt.tight_layout() #used for cleaner layout 

# TODO Interpretation:
# TODO Skewness = 0: Perfectly Normal
# TODO Skewness > 0: Right Skewed (Tail is on the right)
# TODO Skewness < 0: Left Skewed (Tail is on the left)

# * Outlier Detection

# ! sns.boxplot(x=df['total_bill'],palette='rocket')
# The box here shoes the central 50% of the data adn each line of the box tells us the Quartile so first one would be Q1 cnetral would be IQR and and last one is Q3

# ! q1 = df['total_bill'].quantile(0.25)
# ! q3 = df['total_bill'].quantile(0.75)
# ! iqr = q3-q1

# ! lower_bound = q1 - 1.5*iqr
# ! upper_bound = q3 + 1.5*iqr

# ! print(f"lower bound {lower_bound:.2f}")
# ! print(f"upper bound {upper_bound:.2f}")

# ! outliers = df[(df["total_bill"] < lower_bound) | (df['total_bill'] > upper_bound)]
# ! print(f'number of outlier is {len(outliers)}')
# ! print(outliers)

#* Correlation Matrix Calculation

numerical_df = df.select_dtypes(include=(np.number))
corr_mat = numerical_df.corr()

print(corr_mat)

sns.heatmap(corr_mat, annot=True,cmap='coolwarm',fmt='.2f',linewidths=0.3)
plt.title('Correlation Matrix')
plt.show()