import pickle
import pandas as pd

model = pickle.load(open('model_stunting.pkl','rb'))
print('Model loaded.')
print('Feature names in model:', model.feature_names_in_)

X = pd.DataFrame({
    'Age (Month)': [60.0],
    'Weight': [5.0],
    'Height': [120.0],
    'Gender_M': [True]
})
print('\nInput Data:')
print(X)

pred = model.predict(X)
print('\nPrediction:', pred)
