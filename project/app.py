from flask import Flask, render_template, request
import numpy as np
from tensorflow.keras.models import load_model
from PIL import Image

app = Flask(__name__)
model = load_model("brain_tumor_model.h5")

def predict(img):
    img = img.resize((224,224))
    img = np.array(img)/255.0
    img = np.expand_dims(img, axis=0)

    pred = model.predict(img)[0][0]
    return "Tumor Detected" if pred > 0.5 else "No Tumor"

@app.route('/', methods=['GET', 'POST'])
def index():
    result = ""
    if request.method == 'POST':
        file = request.files['file']
        img = Image.open(file)
        result = predict(img)

    return render_template('index.html', result=result)

if __name__ == "__main__":
    app.run(debug=True)

    