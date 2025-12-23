import pandas as pd

df = pd.read_csv("file.csv")

print(df.info())
print(df.isnull().sum())

#Q)1. Find all the unique "Wind Speed" values in the data.
uniqueValue = df["Wind Speed_km/h"].nunique()
print(uniqueValue)
print(df["Wind Speed_km/h"].unique())

#Q)2. Find the number of times when the "Weather is exactly Clear".
print(df.Weather.value_counts())
print(df[df.Weather == 'Clear']) #filtering process
gb = df.groupby('Weather').get_group('Clear') #Group by process
print(gb)

#Q)3. Find the number of times when the 'Wind Speed was exactly 4 km/h'.
speed = df[df["Wind Speed_km/h"] == 4]
print(speed)

#Q)4. Find out all the null values in the data.
print(df.isnull().sum())

#Q)5. Rename the column name "Weather" of the df to "Weather Condition"
df1 = df.rename(columns={'Weather' : 'Weather Condition'}, inplace=True)
print(df)

#Q)6. What is the mean 'Visibility'?
print(df.Visibility_km.mean())

#Q)7. What is the Standard Deviation of 'Pressure' in this data?
print(df.Press_kPa.std())

#Q)8. What is the Variance of 'Relative Humidity' in this data?
print(df['Rel Hum_%'].var())

#Q)9. Find all instances when 'Snow' was recorded.
counts = df['Weather'].value_counts()
print(counts)

print(df[df['Weather']=='Snow']) #filtering process
print(df[df['Weather'].str.contains('Snow')])

#Q)10. Find all the instances when "Wind Speed is above 24" and 'Visibility is 25'.
print(df[(df["Wind Speed_km/h"] > 24) & (df["Visibility_km"] == 25)])

#Q)11. What is the mean value of each column against each 'Weather Condition'?
gb1 = df.groupby("Weather").mean()
print(gb1)

#Q)12. What is the Minimum and Maximum value of each column against each 'Weather'?
minimum = df.groupby("Weather").min()
print(minimum)
maximum = df.groupby("Weather").max()
print(maximum)

#Q)13. Show all the Records where Weather Condition is Fog.
print(df[df["Weather"]=='Fog'])

#Q)14. Find all instances when 'Weather is Clear' or 'Visibility is above 40'.
condition = df[(df["Weather"]=='Clear') | (df['Visibility_km'] > 40)]
print(condition)

#Q)15. Find all instances when:
#A. "Weather is clear" and 'Relative Humidity is grater than 50'
condition2 = df[(df["Weather"]=='Clear') & (df["Rel Hum_%"] > 50)]
print(condition2)

#B. 'Visibility is above 40'
condition3 = df[df['Visibility_km'] > 40]
print(condition3)