# 🔢 DigitClassifier: AI-Powered Handwritten Digit Recognition

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white" alt="Streamlit">
  <img src="https://img.shields.io/badge/TensorFlow-FF6F00?style=flat-square&logo=tensorflow&logoColor=white" alt="TensorFlow">
  <img src="https://img.shields.io/badge/Keras-D00000?style=flat-square&logo=keras&logoColor=white" alt="Keras">
  <img src="https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white" alt="NumPy">
</p>

DigitClassifier is a lightweight, interactive web application that leverages Deep Learning to instantly recognize handwritten digits (0-9) from user-uploaded images.

By combining **Convolutional Neural Networks (CNNs)** and **Streamlit's rapid web framework**, DigitClassifier provides a seamless interface for testing machine learning predictions in real-time, complete with intelligent image preprocessing to handle various image formats.

---

# 🌟 Key Features

## 🧠 Deep Learning Engine
* Powered by a custom-trained Convolutional Neural Network (CNN).
* Accurately classifies handwritten digits from 0 to 9.
* Returns a real-time statistical confidence score for every prediction.

## 🖼️ Intelligent Image Processing
* Automatically resizes uploaded images to the required 28x28 pixel format.
* Converts RGB images to grayscale seamlessly using Pillow (PIL).
* Features **Smart Dynamic Color Inversion**: Detects standard black-on-white drawings and automatically inverts them to the white-on-black format the MNIST model expects, drastically improving real-world accuracy.

## 📊 Interactive Web Interface
* Clean, minimalistic Streamlit user interface.
* Simple drag-and-drop file uploader supporting PNG, JPG, and JPEG.
* Instant visual feedback displaying the extracted number and confidence level.

---

# 🏗️ Technical Architecture

## 1. Machine Learning Pipeline
The core of the application is trained on the standard MNIST database of handwritten digits.

### Dataset Features
* 60,000 training images, 10,000 testing images.
* 28x28 pixel grayscale format.

### Model Architecture (CNN)
* **Input Layer:** `(28, 28, 1)`
* **Conv2D Layer 1:** 16 filters `(3x3)`, ReLU activation
* **MaxPooling2D:** `(2x2)`
* **Conv2D Layer 2:** 32 filters `(3x3)`, ReLU activation
* **Flatten Layer**
* **Dense Output Layer:** 10 units (Softmax activation)

### Training Workflow
```text
Data Loading (MNIST)
        ↓
Normalization (0.0 - 1.0 range)
        ↓
Model Compilation (Adam Optimizer)
        ↓
Training (10 Epochs)
        ↓
Export to model.h5
```

---

# 📊 Model Performance

The Convolutional Neural Network was rigorously trained over 10 epochs and achieved outstanding performance metrics on unseen test data:

* **Overall Accuracy:** 98.89%
* **Precision & Recall:** ~99% consistently across all 10 digit classes.
* **Loss Function:** Sparse Categorical Crossentropy

---

# 🛠️ Tech Stack

## Frontend & Backend
* Python 3.11+
* Streamlit

## Machine Learning
* TensorFlow
* Keras
* NumPy
* Pandas
* Scikit-Learn

## Image Processing
* Pillow (PIL)

---

# 📂 Project Structure

```text
digit-classifier/
├── app.py               # Main Streamlit web application & preprocessing logic
├── src.ipynb            # Jupyter notebook for CNN model architecture & training
├── model.h5             # Saved Keras HDF5 model weights
└── README.md            # Project documentation
```

---

# 🚀 Getting Started

## 1. Prerequisites
Ensure you have Python installed on your machine.

## 2. Clone Repository
```bash
git clone https://github.com/yourusername/digit-classifier.git
cd digit-classifier
```

## 3. Install Dependencies
```bash
pip install streamlit tensorflow numpy pillow pandas scikit-learn
```

## 4. Run the Application
Launch the Streamlit web server:
```bash
streamlit run app.py
```
*The app will automatically open in your browser at `http://localhost:8501`*

---

# 🤝 Contributing
Contributions, suggestions, and feature requests are welcome. 
Feel free to fork the repository, open issues, and submit pull requests to improve the classifier.
---
© 2026 Kunal Singh