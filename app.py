from flask import Flask, render_template, request
import os
from model.predict import predict_image

app = Flask(__name__)

UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():
    file = request.files['image']

    # Save uploaded image
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(filepath)

    # Get prediction + explanation
    result, confidence, reasons = predict_image(filepath)

    return render_template('index.html',
                           prediction=result,
                           confidence=confidence,
                           image_path=filepath,
                           reasons=reasons)


if __name__ == '__main__':
    app.run(debug=True)