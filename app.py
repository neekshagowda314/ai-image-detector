from flask import Flask, render_template, request
import os
from model.predict import predict_image

app = Flask(__name__)

UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


# 🏠 Landing Page
@app.route('/')
def home():
    return render_template('home.html')


# 🤖 App Page
@app.route('/app')
def app_page():
    return render_template('index.html')


# 📤 Prediction Route
@app.route('/predict', methods=['POST'])
def predict():
    file = request.files['image']

    # Save uploaded file
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(filepath)

    # Get prediction, confidence, reasons
    result, confidence, reasons = predict_image(filepath)

    return render_template(
        'index.html',
        prediction=result,
        confidence=confidence,
        image_path=filepath,
        reasons=reasons
    )


# ▶️ Run App
if __name__ == '__main__':
    app.run(debug=True)