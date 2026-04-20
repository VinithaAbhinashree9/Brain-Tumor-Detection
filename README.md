Here’s your content rewritten in a **clean, human, project-report style** 👇

---

#  Brain Tumor Detection using Deep Learning (MobileNetV2)

##  Overview

This project focuses on detecting brain tumors from MRI scan images using Deep Learning. The system uses **Transfer Learning with MobileNetV2**, a pre-trained convolutional neural network, to classify MRI images into two categories:

* ✅ Tumor Present
* ❌ No Tumor

To make the model user-friendly and easy to test, it is deployed using both:

*  **Gradio** for a quick interactive demo
*  **Flask** for a full web application

---

##  Key Features

* Accurate classification of brain MRI images
* Transfer Learning using MobileNetV2
* CNN-based feature extraction for medical images
* Data preprocessing and augmentation for better performance
* Interactive UI using Gradio
* Deployment-ready Flask web application

---

##  Tech Stack

* Python 
* TensorFlow / Keras
* NumPy
* OpenCV / PIL
* Gradio
* Flask

---

##  Dataset Description

The dataset contains MRI images divided into two classes:

```
brain_tumor_dataset/
 ├── yes/   → MRI images with tumor
 └── no/    → MRI images without tumor
```

### Data Preparation:

* Images resized to **224 × 224**
* Dataset split:

  * 80% Training
  * 20% Validation

---

##  Model Architecture

The model is built using **MobileNetV2 (pre-trained on ImageNet)** as the base model.

### Custom Layers Added:

* Global Average Pooling
* Batch Normalization
* Dense Layer (128 neurons)
* Dropout (0.5)
* Output Layer (Sigmoid activation)

---

##  Data Preprocessing

To improve model performance, the following steps were applied:

* Image resizing to 224×224
* MobileNetV2 preprocessing (`preprocess_input`)
* Data augmentation:

  * Random flipping
  * Rotation
  * Zoom

---

##  Training Process

* Optimizer: Adam
* Loss Function: Binary Crossentropy
* Training Strategy:

  * Initially, base model layers were frozen
  * Later, fine-tuning was applied to improve accuracy

### Callbacks used:

* EarlyStopping
* ModelCheckpoint

---

##  Results

* Training Accuracy: ~95%
* Validation Accuracy: ~90% – 95%

*(Results may vary depending on dataset quality and training conditions)*

---

##  Prediction Process

The model takes an MRI image as input and predicts:

*  **Tumor Detected**
*  **No Tumor Detected**

---

##  Gradio Demo

To run the interactive demo:

```bash
python app_gradio.py
```

Upload an MRI image and get instant predictions.

---

##  Flask Web Application

To run the web app:

```bash
python app.py
```

Then open in browser:

```
http://127.0.0.1:5000/
```

---

##  Project Structure

```
brain_tumor_DLproject/
│
├── brain_tumor_dataset/
├── brain_tumor_mobilenet.h5
├── app.py
├── app_gradio.py
├── train_model.ipynb
├── templates/
│     └── index.html
└── README.md
```

---

##  Future Improvements

* Use larger and more diverse medical datasets
* Experiment with advanced models like ResNet and EfficientNet
* Add evaluation metrics like confusion matrix and ROC curve
* Deploy on cloud platforms like AWS, Render, or Hugging Face

---

##  Author

**Vinitha Abhinashree M**
AI Trainee | Data Science Enthusiast

---

##  Conclusion

This project demonstrates how **Transfer Learning** can be effectively applied to medical imaging tasks. It highlights the potential of Deep Learning in assisting early detection of brain tumors, making it a valuable real-world AI application.

