Run Hack 112.py

Disparities in Maternal Mortality

Project Description: Every year, hundreds of race-related maternal mortalities go unnoticed. Our app aims to shed light on this critical issue by offering a clear and accessible platform for viewing these statistics. We have developed an interactive map that highlights each state in the US, displaying the maternal mortality rates for both Black and White women upon selection. Additionally, our app features a comprehensive data analysis using linear regression to provide deeper insights into these disparities.

By bringing visibility to these alarming statistics, we hope to drive awareness and action toward addressing and reducing maternal mortality rates among Black and White women across the nation.

Modules:
pandas 
seaborn 
matplotlib.pyplot 
csv 
sklearn 
numpy


import pandas as pd
dataa = pd.read_csv("finalcolab.csv", header=0)


dataa= dataa.drop(['sex_name', 'measure_name',"measure_id", "sex_id", "lower", "upper", "age_group_name", 'measure_id', 'measure_name', 'location_id', 'sex_id' , 'sex_name', 'age_group_id', 'metric_id', 'metric_name'], axis = 1)
dataa.head(n=10)
dataa.columns

dataa.columns = ['state', 'race', 'year' ,'mmr']
dataa=dataa.drop(dataa.index[(dataa["race"]=="Hispanic and any race")], axis = 0)
dataa=dataa.drop(dataa.index[(dataa["race"]=="Non-Hispanic American Indian and Alaska Native")], axis = 0)
dataa= dataa.drop(dataa.index[(dataa["race"]=="Non-Hispanic Asian, Native Hawaiian, or Other Pacific Islander")], axis = 0)
dataa= dataa.drop(dataa.index[(dataa["race"]=="All racial and ethnic groups")], axis = 0)


dataa= dataa.drop(dataa.index[(dataa["year"]==1999)], axis = 0)
dataa= dataa.drop(dataa.index[(dataa["year"]== 2000 )], axis = 0) # |
dataa= dataa.drop(dataa.index[(dataa["year"]== 2001)], axis = 0) # |
dataa= dataa.drop(dataa.index[(dataa["year"]==2002 )], axis = 0)
dataa= dataa.drop(dataa.index[(dataa["year"]== 2003)], axis = 0)
dataa= dataa.drop(dataa.index[(dataa["year"]==2004)], axis = 0)
dataa= dataa.drop(dataa.index[(dataa["year"]==2005 )], axis = 0)
dataa= dataa.drop(dataa.index[(dataa["year"]==2006)], axis = 0)
dataa= dataa.drop(dataa.index[(dataa["year"]==2007)], axis = 0)
dataa= dataa.drop(dataa.index[(dataa["year"]==2008)], axis = 0)
dataa= dataa.drop(dataa.index[(dataa["year"]==2009)], axis = 0)
dataa= dataa.drop(dataa.index[(dataa["year"]==2010)], axis = 0)
dataa= dataa.drop(dataa.index[(dataa["year"]==2011)], axis = 0)
dataa= dataa.drop(dataa.index[(dataa["year"]==2012)], axis = 0)
dataa= dataa.drop(dataa.index[(dataa["year"]==2013)], axis = 0)
dataa.head()
dataa.columns


dataa= dataa.groupby(['state', 'race'])['mmr'].mean().reset_index()




dataa= dataa.rename(columns={'mmr': 'average mmr'})
dataa['race']= dataa['race'].replace({"Non-Hispanic Black": '0', "Non-Hispanic White": '1'})
blackdata= dataa.loc[dataa['race'] == '0']
whitedata= dataa.loc[dataa['race'] == '1']






#cited from chatgpt :D
state_mapping = {state: i+1 for i, state in enumerate(dataa['state'].unique())}
dataa['state_num'] = dataa['state'].map(state_mapping)


# Separate the data for Black and White
blackdata = dataa.loc[dataa['race'] == '0']
whitedata = dataa.loc[dataa['race'] == '1']
# Sort by state_num for proper alignment
blackdata = blackdata.sort_values(by='state_num')
whitedata = whitedata.sort_values(by='state_num')


# Plot the data
plt.figure(figsize=(12, 6))


# Plot for Black maternal mortality rate
plt.plot(
   blackdata['state_num'],
   blackdata['average mmr'],
   label='Black MMR',
   marker='o',
   color='#A16869'
)


# Plot for White maternal mortality rate
plt.plot(
   whitedata['state_num'],
   whitedata['average mmr'],
   label='White MMR',
   marker='o',
   color='#DFBCB9'
)


# Customize the plot
plt.xticks(ticks=list(state_mapping.values()), labels=list(state_mapping.keys()), rotation=90)
plt.xlabel('States')
plt.ylabel('Average Maternal Mortality Rate')
plt.title('Maternal Mortality Rates by Race Across States')
plt.legend()
plt.tight_layout()


# Show the plot
plt.show()











from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score


# Set a threshold for classification (e.g., 50)
threshold = 50
dataa['high_mmr'] = (dataa['average mmr'] > threshold).astype(int)  # 1 if above threshold, 0 otherwise


# Features: state_num, race, and average MMR
X = dataa[['state_num', 'race', 'average mmr']]
y = dataa['high_mmr']  # Target variable: high MMR (1/0)


# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)


# Train logistic regression model
log_reg = LogisticRegression()
log_reg.fit(X_train, y_train)


# Predict on test set
y_pred = log_reg.predict(X_test)


# Evaluate model
# print("Accuracy:", accuracy_score(y_test, y_pred))
# print("\nClassification Report:\n", classification_report(y_test, y_pred))


# Visualize classification results
plt.figure(figsize=(10, 4))
plt.scatter(X_test['state_num'], y_test, label='Actual', alpha=0.6, color='#A16869')
plt.scatter(X_test['state_num'], y_pred, label='Predicted', alpha=0.6, color='#DFBCB9')
plt.xticks(ticks=list(state_mapping.values()), labels=list(state_mapping.keys()), rotation=90)
plt.xlabel("States")
plt.ylabel("Urgent Action Needed (1=Yes, 0=No)")
plt.title("Logistic Regression: Classification of High MMR States")
plt.legend()
plt.tight_layout()
plt.show()






Run Hack 112.py

