# GlucoScope — Diabetes Progression Prediction

A Flask web app that predicts diabetes progression using machine learning on health indicators such as cholesterol, LDL, BMI, and glucose levels.

---

## 🚀 Features
- Predicts diabetes progression based on patient health parameters.  
- Built with **Flask** (backend) and **HTML/CSS** (frontend).  
- Machine Learning model powered by **Decision Tree Regression**.  
- Uses the well-known **Diabetes dataset from scikit-learn**.  
- Simple and intuitive UI for easy health risk assessment.  

---

## 🧠 Algorithm Used
This project uses a **Decision Tree Regressor** from `scikit-learn` to model the relationship between input health features and diabetes progression scores.  
- Decision Tree Regression is chosen for its interpretability and ability to handle nonlinear feature interactions.  

---

## 📊 Dataset
The model is trained on the **Diabetes dataset** provided by `sklearn.datasets`.  
- The dataset consists of **442 samples** with **10 baseline features**, including:  
  - Age  
  - Sex  
  - Body Mass Index (BMI)  
  - Average Blood Pressure  
  - Serum measurements (S1–S6, e.g., cholesterol, LDL, HDL, etc.)  
- Target: Quantitative measure of **diabetes progression** one year after baseline.  

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/AMIYA-debug/diabetes-progression-prediction.git
cd diabetes-progression-prediction
