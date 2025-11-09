import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor  
from sklearn.metrics import mean_squared_error

file_path = '/Users/zuhairsaeed/Library/CloudStorage/OneDrive-Personal/SLU/Business Analytics/Marketing Game/Saeed.MarketingGame.xlsx'
data = pd.read_excel(file_path)

print("Raw Data for Fridays:")
friday_data = (data[data['dayOfWeek'].str.strip() == 'Friday'])
print(data[data['dayOfWeek'].str.strip() == 'Friday'])
print(friday_data)

# Strip whitespace from column names
data.columns = data.columns.str.strip()

# One-hot encode the 'dayOfWeek', 'mediaType', and 'postingTime' columns
data = pd.get_dummies(data, columns=['dayOfWeek', 'mediaType', 'postingTime'], drop_first=False)

print("Columns in dataset after one-hot encoding:", data.columns.tolist())

# Check for existence of dayOfWeek_Friday and other days
for day in ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']:
    day_column_name = f'dayOfWeek_{day}'
    if day_column_name in data.columns:
        print(f"{day_column_name} exists.")
    else:
        print(f"Warning: {day_column_name} does not exist in the DataFrame.")

# Define features and target variable
X = data.drop(columns=['impressions'])
y = data['impressions']

# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train the model using Random Forest Regressor
rf_model = RandomForestRegressor(n_estimators=100, random_state=42)  # 100 trees
rf_model.fit(X_train, y_train)

# Make predictions
y_pred = rf_model.predict(X_test)

# Calculate Mean Squared Error
mse = mean_squared_error(y_test, y_pred)
print(f"Mean Squared Error: {mse}")

# Function to calculate maximum average impressions for a specific day
def calculate_max_average_impressions(day_name):
    day_column_name = f'dayOfWeek_{day_name}'
    if day_column_name not in data.columns:
        print(f"Warning: {day_column_name} does not exist in the DataFrame.")
        return None, None, None, 0  # No data for this day

    conditions = (data[day_column_name] == 1)
    filtered_data = data[conditions]

    if filtered_data.empty:
        print(f"No data available for {day_name}.")
        return None, None, None, 0  # No data for this day

    best_combination = filtered_data.loc[filtered_data['impressions'].idxmax()]

    media_type = best_combination.filter(like='mediaType_').idxmax().replace('mediaType_', '')
    posting_time = best_combination.filter(like='postingTime_').idxmax().replace('postingTime_', '')
    post_length = best_combination['postLength']

    return media_type, posting_time, post_length, best_combination['impressions']

# Mapping of day numbers to names for 30 days
days_of_week_map = {
    1: "Sunday", 2: "Monday", 3: "Tuesday", 4: "Wednesday", 5: "Thursday",
    6: "Friday", 7: "Saturday", 8: "Sunday", 9: "Monday", 10: "Tuesday",
    11: "Wednesday", 12: "Thursday", 13: "Friday", 14: "Saturday",
    15: "Sunday", 16: "Monday", 17: "Tuesday", 18: "Wednesday", 19: "Thursday",
    20: "Friday", 21: "Saturday", 22: "Sunday", 23: "Monday", 24: "Tuesday",
    25: "Wednesday", 26: "Thursday", 27: "Friday", 28: "Saturday",
    29: "Sunday", 30: "Monday"
}

# Iterate through each day of the month (1 to 30) to get best combinations
best_combinations = []
for day in range(1, 31):  # Loop from 1 to 30
    day_name = days_of_week_map[day]
    print(f"Calculating best impressions for {day_name} (Day {day})...")
    media_type, posting_time, post_length, max_impressions = calculate_max_average_impressions(day_name)
    
    # Check if media_type is None before appending
    if media_type is not None:
        best_combinations.append((day, media_type, posting_time, post_length, max_impressions, day_name))

# Sort the best combinations based on the day number
best_combinations.sort(key=lambda x: x[0])  # Sort by the first element (day number)

# Calculate total and average impressions
total_impressions = sum(combination[4] for combination in best_combinations)  # Sum of max impressions
average_impression_score = total_impressions / len(best_combinations) if best_combinations else 0  # Average over available days

# Output the sorted best combinations and average impression score
for combination in best_combinations:
    print(f"Day: {combination[0]}")
    print(f"Media Type: {combination[1]}")
    print(f"Posting Time: {combination[2]}")
    print(f"Post Length: {combination[3]}")
    print(f"Estimated Impressions: {combination[4]:.2f}")
    print(f"Max Impressions: {combination[4]}")
    print(f"dayOfWeek_: {combination[5]}")
    print()  # For better readability

# Output the total and average impression score
print(f"Total Impressions over 30 days: {total_impressions}")
print(f"Average Impression Score after 30 days: {average_impression_score:.2f}")

# At the end of ML.py, after calculating best_combinations
predictions = []

for combination in best_combinations:
    predictions.append({
        'day': combination[0],
        'media_type': combination[1],
        'posting_time': combination[2],
        'post_length': combination[3],
        'estimated_impressions': combination[4]  # Changed to estimated_impressions for clarity
    })

# Output the predictions
print("Predictions:")
for prediction in predictions:
    print(prediction)


import json

# Output the predictions to a JSON file
with open('ForrestPredictions.json', 'w') as json_file:
    # Convert any potential `int64` or `float64` to native Python types
    for prediction in predictions:
        prediction['day'] = int(prediction['day'])
        prediction['post_length'] = float(prediction['post_length'])  # Ensure it’s a Python float
        prediction['estimated_impressions'] = float(prediction['estimated_impressions'])

    json.dump(predictions, json_file, indent=4)

print("Predictions saved to ForrestPredictions.json")
