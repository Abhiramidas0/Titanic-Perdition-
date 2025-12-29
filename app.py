from flask import Flask, request

import pickle
import numpy as np

app = Flask(__name__)

model = pickle.load(open('titanic.pkl','rb'))

@app.route('/')
def home():
    return 'Titanic Survival Prediction API'

@app.route('/predict',methods=['POST'])
def predict():
    data = request.get_json(force=True)

    features = [
        data['Pclass'],
        data['Sex'],
        data['Age']
    ]

    prediction = model.predict([np.array(features)])

    return f"Survival Prediction: {int(prediction[0])}"


if __name__ == '__main__':
    app.run(debug=True)


# from flask import Flask ,request
# app=Flask(__name__)
# @app.route('/')
# def home():
#     return "Hello From Flask"

# @app.route('/contact')
# def contact():
#     return "Contact to abc@gmail.com"

# @app.route('/login',methods=['GET','POST'])
# def login():
#     if request.method=='GET':
#         return "You are in GET Mode"
#     else:
#         data=request.get_json()
#         if not data:
#             return f"Data not found"
#         name=data.get('name')
#         age=data.get('age')
#         return f"username={name}\nage={age}"

# if __name__ == '__main__':
#     app.run(debug=True)