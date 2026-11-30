# Dataset Overview: This dataset contains 110,527 medical appointments in Brazil with 14 associated variables, including patient demographics, appointment details, and whether the patient showed up for the appointment.

# To identify what drives patient no-shows so clinics can improve scheduling and reduce wasted resources, we will perform data cleaning and feature engineering on this dataset.

import pandas as pd

pd.set_option('display.max_columns', None)  # Display all columns

# Load raw dataset
file_path = 'data/raw/appointments.csv'
df = pd.read_csv(file_path)

# Display basic structural info
print("Dataset Shape:", df.shape)
print("\nColumn Info:")
df.info()

print("\nFirst 10 rows:")
print(df.head(10))
