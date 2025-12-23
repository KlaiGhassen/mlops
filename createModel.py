import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import LinearSVC
from sklearn.metrics import accuracy_score, classification_report
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.linear_model import Lasso
from sklearn import metrics
from sklearn.metrics import confusion_matrix
import joblib
def prepare():
	data_filename = 'Churn_Modelling(in).csv'
	df = pd.read_csv(data_filename)
	from sklearn.preprocessing import LabelEncoder
	encoder = LabelEncoder()
	df['Gender'] = encoder.fit_transform(df['Gender'])
	columns_to_drop = ['Surname','Geography']
	df =df.drop(columns_to_drop,axis=1)
	x=df.drop(['Exited'],axis=1)
	y= df['Exited']
	from sklearn.model_selection import train_test_split
	x_train , x_test , y_train , y_test = train_test_split(x,y,test_size =0.2,random_state=1)
	print(x_test)
	return x_train , x_test , y_train , y_test
def training(x_train,y_train):
	from sklearn.ensemble import RandomForestClassifier
	rf = RandomForestClassifier(n_estimators=100,random_state=42)
	rf.fit(x_train,y_train)
	joblib.dump(rf,"model.joblib")
	print("model created")
	return rf

def predeicte(x_test):
	model=joblib.load("model.joblib")
	x=model.predict(x_test)
	print(x)
	return x
def evaluate_model(model, x_test, y_test):
	y_pred = model.predict(x_test)
	accuracy = accuracy_score(y_test, y_pred)
	print(f"Accuracy: {accuracy}")
	return accuracy

def main():
	x_train, x_test, y_train, y_test = prepare()
	model=training(x_train,y_train)
	evaluate_model(model,x_test,y_test)
if __name__=="__main__":
	main()
