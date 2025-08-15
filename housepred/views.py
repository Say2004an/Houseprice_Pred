from django.conf import settings
from django.shortcuts import render
from django.http import JsonResponse
import pandas as pd
import joblib
import os
import json

# Load model at startup
MODEL_PATH = os.path.join(settings.BASE_DIR, 'model.pkl')
model = joblib.load(MODEL_PATH)  # pipeline with preprocessing + regression

def home(request):
    return render(request, 'home.html')

def predict(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)

            # Create DataFrame with same column names as in training
            features_df = pd.DataFrame([{
                "area": float(data['area']),
                "bedrooms": int(data['bedrooms']),
                "bathrooms": int(data['bathrooms']),
                "stories": int(data['stories']),
                "mainroad": data['mainroad'],
                "guestroom": data['guestroom'],
                "basement": data['basement'],
                "hotwaterheating": data['hotwaterheating'],
                "airconditioning": data['airconditioning'],
                "parking": int(data['parking']),
                "prefarea": data['prefarea'],
                "furnishingstatus": data['furnishingstatus']
            }])

            prediction = model.predict(features_df)[0]
            return JsonResponse({'prediction': float(prediction)})

        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)

    return JsonResponse({'error': 'Invalid request'}, status=400)