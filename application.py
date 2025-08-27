#flask, pandas, scikit-learn, pickle-mixin
#Flask is a lightweight and flexible web framework for Python. It provides the tools and libraries needed to build web applications with ease
from flask import Flask, render_template, request
import pandas as pd
import pickle
import numpy as np

app = Flask(__name__)

model = pickle.load(open('LinearRegressionModel.pkl','rb'))
df = pd.read_csv('Cleaned_data.csv')        #we need columns values such as year, comp name, etc....
    
@app.route('/')
def index():
    company = sorted(df['company'].unique())
    car_model = sorted(df['name'].unique())
    year = sorted(df['year'].unique(), reverse=True)
    fuel_type = sorted(df['fuel_type'].unique())

    company.insert(0, "Select Company")
    return render_template('index.html', companies=company, car_models=car_model, years=year, fuel_types = fuel_type)

@app.route('/predict',methods=['POST'])
def predict():
     
     company = request.form.get('company')
     car_model = request.form.get('car_model')
     year = int(request.form.get('year'))
     fuel_type = request.form.get('fuel_type')
     kms_driven = int(request.form.get('Kilometers_driven'))

     prediction = model.predict(pd.DataFrame([[car_model, company, year, kms_driven, fuel_type]], columns=['name','company','year','kms_driven','fuel_type']))
     print(type(str(prediction[0])))
     return str(np.round(prediction[0],2))


if __name__ == "__main__":
    app.run(debug=True)
