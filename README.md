# ⚽ AI Football Player Overall Rating Predictor

An AI-powered web application that predicts the **overall rating of a football player** based on their physical attributes, position, and performance statistics using **Machine Learning**. The application is built with **Flask** and uses **Random Forest Regression** models trained on the FIFA 23 player dataset.

---

## 🚀 Features

- Predicts the overall rating of football players.
- Separate Machine Learning models for:
  - 🧤 Goalkeepers
  - ⚽ Outfield Players
- Interactive and responsive Flask web interface.
- Position-specific input fields.
- Fast and accurate predictions using Random Forest Regression.

---

## 🛠️ Technologies Used

### Programming Language
- Python

### Machine Learning
- Scikit-learn
- Gradient Boosting Regression for outfield model
- Linear Regression for GK model
- Pandas
- NumPy
- Joblib

### Web Framework
- Flask

### Frontend
- HTML5
- CSS3
- JavaScript

### Model Training
- Google Colab

---

## 🌐 Live Demo

You can access the deployed application here:

**🔗 https://footballiq-ai-uy5z.onrender.com**

---

## 📁 Project Structure

```
Football Player Overall Rating Predictor/
│
├── app.py
│
├── dataset/
│   └── players_fifa23.csv
│
├── model/
│   ├── gk_model.pkl
│   ├── outfield_model.pkl
│   └── outfield_encoder.pkl
│
├── templates/
│   └── prediction.html
│
├── training/
│   └── Player Overall Rating Predictor.ipynb
│   
└── __pycache__/
```

> **Note:** The `dataset` folder is not included in this repository.

---

## 📊 Machine Learning Workflow

1. Load the FIFA 23 player dataset.
2. Split the dataset into:
   - Goalkeepers
   - Outfield Players
3. Preprocess the data.
4. Encode outfield player positions using One-Hot Encoding.
5. Train Gradient Boosting Regression model for outfield players.
6. Train Linear Regression model for Goalkeepers.
7. Save the trained models using Joblib.
8. Load the models into the Flask application for prediction.

---

## 📌 Input Features

### Goalkeeper Model

- Age
- Height
- Weight
- Diving
- Handling
- Kicking
- Reflexes
- Positioning

### Outfield Model

- Age
- Height
- Weight
- Position
- Pace
- Shooting
- Passing
- Dribbling
- Defending
- Physicality

---

## 📈 Output

The application predicts the player's **Overall Rating**.

---

## ▶️ How to Run

### 1. Clone the Repository

```bash
git clone https://github.com/Jewel-Joseph-Lijo/FootballIQ-AI_Player_Overall_Rating_Predictor.git
```

### 2. Navigate to the Project Folder

```bash
cd football-player-overall-rating-predictor
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Flask Application

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

## 📦 Required Python Libraries

- Flask
- pandas
- numpy
- scikit-learn
- joblib

Install them using:

```bash
pip install -r requirements.txt
```

---

## 📚 Dataset

The dataset used for training is **not included** in this repository.

Please download the FIFA 23 player dataset from its kaggle and place it in:

```
dataset/
```

---

## 👨‍💻 Author

**Jewel Joseph Lijo**

BCA Student | Python Developer | Machine Learning Enthusiast

---

## ⭐ Future Enhancements

- Support for multiple ML algorithms.
- Player comparison feature.
- Model performance visualization.
- Batch prediction using CSV upload.
- Deployment on Render or Railway.
- Dark/Light theme toggle.

---

## 📄 License

This project is intended for educational and personal learning purposes.