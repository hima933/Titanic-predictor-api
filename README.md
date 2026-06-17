# Titanic Survival Predictor 🚢

A Machine Learning web application built using FastAPI that predicts whether a passenger would have survived the Titanic disaster based on passenger details.

## Features

- Predict Titanic passenger survival
- FastAPI backend
- HTML + CSS frontend using Jinja2 templates
- Machine Learning model trained using Logistic Regression
- Form-based user input
- Displays prediction result in a separate result page

## Technologies Used

- Python
- FastAPI
- Scikit-Learn
- Pandas
- NumPy
- Jinja2 Templates
- HTML
- CSS

## Project Structure

```text
titanic_predictor/
│
├── main.py
├── model.py
├── titanic_model.pkl
├── requirements.txt
├── README.md
│
├── templates/
│   ├── user.html
│   └── result.html
│
├── static/
│   ├── styles.css
│   └── result_styles.css
│
└── .gitignore
```

## How It Works

1. User enters:
   - Passenger Class (Pclass)
   - Gender
   - Age
   - Fare

2. FastAPI receives the form data.

3. The trained Logistic Regression model predicts survival.

4. The result is displayed on a result page.

## Running the Project Locally

### Clone Repository

```bash
git clone <https://github.com/hima933/Titanic-predictor-api   >
cd titanic_predictor
```

### Create Virtual Environment

```bash
python -m venv myenv
```

### Activate Virtual Environment

Windows:

```bash
myenv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run FastAPI Server

```bash
uvicorn main:app --reload
```

### Open in Browser

```text
http://127.0.0.1:8000/template
```

## Machine Learning Model

- Algorithm: Logistic Regression
- Dataset: Titanic Dataset
- Features Used:
  - Pclass
  - Sex
  - Age
  - Fare


## Author

Hima Bindu