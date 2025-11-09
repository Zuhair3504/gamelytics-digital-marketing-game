# Gamelytics Digital Marketing Game 

A machine-learning and automation simulation from **Gamelytics** focused on optimizing social media marketing performance.  
The project models and predicts LinkedIn post engagement (impressions) based on timing, media type, and post length.

---

##  Overview
- Automated daily post simulations using Selenium.
- Trained machine-learning models (Linear Regression & Random Forest) to estimate impression outcomes.
- Exported prediction files (`JSON`) showing optimal posting strategies.

---

## ⚙️ Models Used
- **Linear Regression** for baseline trend estimation  
- **Random Forest Regressor** for non-linear feature optimization  
- **Ensemble comparison** to evaluate post type and timing impact  

---

##  Key Results
- Random Forest achieved highest accuracy (lowest MSE).  
- Best results came from evening posts with image content between 5k–10k characters.  

---

##  Tech Stack
`Python`, `Pandas`, `Scikit-Learn`, `Selenium`, `Matplotlib`, `JSON`

---

##  Repository Structure
gamelytics-digital-marketing-game/
├── scripts/
│ ├── marketing_game_runner.py
│ ├── random_forest_model.py
│ └── linear_regression_model.py
├── outputs/
│ ├── forrest_predictions.json
│ └── linear_predictions.json
└── docs/
└── digital_marketing_game_description.pdf

---

##  Author
**Zuhair Saeed**  
Finance & Business Analytics | Saint Louis University  
[github.com/Zuhair3504](https://github.com/Zuhair3504)
