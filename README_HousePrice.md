# 🏡 California House Price Prediction Model  
A Machine Learning Prediction App Built with Python & Scikit-Learn

This repository contains an end-to-end machine learning project that predicts median house prices in California using the California Housing Dataset. The project demonstrates the full ML lifecycle: data preprocessing, feature engineering, model training, evaluation, and deployment via a Python application.

---

## 📌 Overview

This project includes:

- A trained ML regression model stored inside `california_houseprice_model/`
- A prediction script (`hpp.py`) that allows users to input features and receive a price estimate
- Preprocessing tools (scalers/encoders) saved for consistent inference
- A clean and reproducible structure suitable for deployment or further development

---

## 📂 Project Structure

```
📦 California-House-Price-Prediction
│
├── hpp.py                               # Main prediction application
├── california_houseprice_model/          # Serialized model + preprocessors
│   ├── model.pkl                         # Trained machine learning model
│   ├── scaler.pkl                        # Scaler used for numerical features
│   ├── encoder.pkl                       # Encoder for categorical features (if used)
│   └── metadata.json                     # Optional metadata about features/model
│
└── README.md                             # Project documentation
```

---

## 🧠 Machine Learning Model

The model is based on the **California Housing Dataset**, containing geographic and socioeconomic variables.

### Features Typically Used

- Median Income  
- House Age  
- Average Rooms Per Household  
- Average Bedrooms Per Household  
- Population  
- Latitude  
- Longitude  
- Ocean Proximity (encoded)

### ML Pipeline

1. **Data Loading & Cleaning**
   - Handling missing values
   - Encoding categorical variables
   - Scaling numerical features

2. **Feature Engineering**
   - Creating aggregated or normalized attributes
   - Removing skew/outliers (if applied)

3. **Model Training**
   - Algorithms often tested:
     - Linear Regression  
     - Decision Tree Regressor  
     - Random Forest Regressor  
     - Gradient Boosting Regressor  

4. **Model Evaluation**
   - Metrics such as:
     - RMSE (Root Mean Squared Error)
     - MAE (Mean Absolute Error)
     - R² Score

5. **Deployment**
   - The final model, scaler, and encoders are saved
   - `hpp.py` loads these and predicts based on user inputs

---

## 🚀 Running the Model Locally

### 1️⃣ Install Dependencies
If you have a `requirements.txt`, install it using:

```bash
pip install -r requirements.txt
```

Otherwise, ensure you have:

```bash
pip install numpy pandas scikit-learn
```

### 2️⃣ Run the Prediction Script

```bash
python hpp.py
```

You will be prompted to enter values for each feature.  
The script then outputs the **predicted house price**.

---

## 🔧 How the Prediction Works in `hpp.py`

- Loads the trained model (`model.pkl`)  
- Loads the scaler/encoder for preprocessing  
- Accepts user input  
- Transforms input to match training pipeline  
- Outputs final **predicted price**

---

## 📈 Future Improvements

- Create a Streamlit web app for interactive predictions  
- Visualize feature importance  
- Add SHAP explanations for interpretability  
- Deploy to a cloud service (Streamlit Cloud, Heroku, AWS, etc.)  
- Incorporate spatial visualizations (heatmaps, maps, etc.)

---

## 🤝 Contributions

Feel free to open issues or submit pull requests to improve this project.

---

## 📜 License

This project is released under the MIT License.
