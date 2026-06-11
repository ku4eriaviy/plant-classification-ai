from flask import Flask, request, jsonify, render_template_string
import joblib
import numpy as np

app = Flask(__name__)

# Загрузка модели и энкодеров
model = joblib.load('models/plant_classifier.pkl')
scaler = joblib.load('models/scaler.pkl')
le_color = joblib.load('models/le_color.pkl')
le_growth = joblib.load('models/le_growth.pkl')
le_species = joblib.load('models/le_species.pkl')

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Классификация растений</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 600px; margin: 50px auto; padding: 20px; background: #f5f5f5; }
        h1 { color: #2c5f2d; text-align: center; }
        .form-group { margin-bottom: 15px; }
        label { display: block; margin-bottom: 5px; font-weight: bold; color: #333; }
        input, select { width: 100%; padding: 10px; border: 1px solid #ccc; border-radius: 5px; box-sizing: border-box; }
        button { width: 100%; padding: 12px; background: #2c5f2d; color: white; border: none; border-radius: 5px; cursor: pointer; font-size: 16px; margin-top: 10px; }
        button:hover { background: #1e4220; }
        .result { margin-top: 20px; padding: 15px; background: #e8f5e9; border-radius: 5px; text-align: center; font-size: 18px; color: #2c5f2d; }
        .error { background: #ffebee; color: #c62828; }
    </style>
</head>
<body>
    <h1> Классификация растений</h1>
    <form id="plantForm">
        <div class="form-group">
            <label>Длина листа (см):</label>
            <input type="number" step="0.01" name="leaf_length" required min="0">
        </div>
        <div class="form-group">
            <label>Ширина листа (см):</label>
            <input type="number" step="0.01" name="leaf_width" required min="0">
        </div>
        <div class="form-group">
            <label>Высота стебля (см):</label>
            <input type="number" step="0.01" name="stem_height" required min="0">
        </div>
        <div class="form-group">
            <label>Размер цветка (см):</label>
            <input type="number" step="0.01" name="flower_size" required min="0">
        </div>
        <div class="form-group">
            <label>Цвет:</label>
            <select name="color" required>
                <option value="">Выберите...</option>
                {% for c in colors %}<option value="{{ c }}">{{ c }}</option>{% endfor %}
            </select>
        </div>
        <div class="form-group">
            <label>Условия роста:</label>
            <select name="growth" required>
                <option value="">Выберите...</option>
                {% for g in growths %}<option value="{{ g }}">{{ g }}</option>{% endfor %}
            </select>
        </div>
        <button type="submit">Определить вид растения</button>
    </form>
    <div id="result"></div>

    <script>
        document.getElementById('plantForm').addEventListener('submit', async function(e) {
            e.preventDefault();
            const formData = new FormData(this);
            const data = Object.fromEntries(formData);
            
            try {
                const response = await fetch('/predict', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify(data)
                });
                const result = await response.json();
                
                if (result.error) {
                    document.getElementById('result').innerHTML = `<div class="result error">${result.error}</div>`;
                } else {
                    document.getElementById('result').innerHTML = `<div class="result">Вид растения: <b>${result.prediction}</b></div>`;
                }
            } catch (err) {
                document.getElementById('result').innerHTML = `<div class="result error">Ошибка соединения</div>`;
            }
        });
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(
        HTML_TEMPLATE, 
        colors=list(le_color.classes_), 
        growths=list(le_growth.classes_)
    )

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        
        features = np.array([[
            float(data['leaf_length']),
            float(data['leaf_width']),
            float(data['stem_height']),
            float(data['flower_size']),
            le_color.transform([data['color']])[0],
            le_growth.transform([data['growth_condition' if 'growth_condition' in data else 'growth']])[0]
        ]])
        
        features_scaled = scaler.transform(features)
        prediction = model.predict(features_scaled)[0]
        plant_name = le_species.inverse_transform([prediction])[0]
        
        return jsonify({'prediction': plant_name})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)