import pandas as pd

#Load my CSV file into a pandas DataFrame
df = pd.read_csv('dataset/weather.csv')

#Display the first 5 rows of the DataFrame
# print(df.head())

#Accessing a specific column with first row
# print(df['EST'])

#Access multiple columns 
# print(df[['EST', 'Temperature']])

#Get the max value of temperature
# print(df['Temperature'].max())

#Select the dates where it was raining
# print(df['EST'][df['Events'] == 'Rain'])

#Increase the temperature by 5 degrees for all rows and store it in new column
# df['NewTemp'] = df['Temperature'] + 5
# print(df)

#Get the mean of the WindSpeed
print(df['WindSpeedMPH'].mean())
