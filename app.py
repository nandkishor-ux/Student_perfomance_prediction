print("App starting...")
from flask import Flask, render_template, request
import pickle
from pathlib import Path
import pandas as pd

app = Flask(__name__)
with (Path(__file__).resolve().parent / 'model.pkl').open('rb') as model_file:
    model = pickle.load(model_file)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    limits = {'gender': 1, 'race': 4, 'parent_edu': 5, 'lunch': 1, 'test_prep': 1, 'reading_score': 100, 'writing_score': 100}
    try:
        values = {key: int(request.form[key]) for key in limits}
        if any(not 0 <= values[key] <= limit for key, limit in limits.items()):
            raise ValueError('Out of range')
    except (KeyError, ValueError):
        return render_template('index.html', error='Please enter valid values for every field.'), 400
    data = pd.DataFrame([{
        'gender': values['gender'],
        'race/ethnicity': values['race'],
        'parental level of education': values['parent_edu'],
        'lunch': values['lunch'],
        'test preparation course': values['test_prep'],
        'reading score': values['reading_score'],
        'writing score': values['writing_score']
    }])
    result = model.predict(data)[0]
    return render_template('index.html', prediction=round(result, 1))

if __name__ == '__main__':
    app.run()