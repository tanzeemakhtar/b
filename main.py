from flask import Flask, render_template
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.image import load_img, img_to_array
import numpy as np
import os

# Initialize Flask app
app = Flask(__name__)

# Load model
model = load_model('model.h5')

# Class labels
class_labels = ['pituitary', 'glioma', 'notumor', 'meningioma']

# Your fixed image path (corrected)
FIXED_IMAGE_PATH = r"C:\Users\atanz\OneDrive\Desktop\BrainTumor\Testing\glioma\Te-gl_0027.jpg"

# -------------------------
# Prediction function
# -------------------------
def predict_tumor(image_path):
    IMAGE_SIZE = 128

    img = load_img(image_path, target_size=(IMAGE_SIZE, IMAGE_SIZE))
    img_array = img_to_array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    predictions = model.predict(img_array)
    predicted_class_index = np.argmax(predictions, axis=1)[0]
    confidence_score = np.max(predictions, axis=1)[0]

    if class_labels[predicted_class_index] == "notumor":
        return "No Tumor Found", confidence_score
    else:
        return f"Tumor Detected: {class_labels[predicted_class_index]}", confidence_score

# -------------------------
# Main Page – Automatically predicts your fixed image
# -------------------------
@app.route('/')
def index():
    result, confidence = predict_tumor(FIXED_IMAGE_PATH)

    return render_template(
        'index.html',
        result=result,
        confidence=f"{confidence * 100:.2f}%",
        file_path=FIXED_IMAGE_PATH
    )

# -------------------------
# Run the app
# -------------------------
if __name__ == '__main__':
    app.run(debug=True)
