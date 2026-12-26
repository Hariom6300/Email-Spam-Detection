# Email Spam Detection Using Machine Learning

## Project Overview
This project uses Machine Learning to classify text messages as **Spam** or **Ham (Not Spam)**. It uses Natural Language Processing (NLP) and the Naive Bayes algorithm to identify unwanted messages.

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- TF-IDF Vectorization
- Multinomial Naive Bayes
- Joblib

## Machine Learning Algorithm
- TF-IDF (Text Feature Extraction)
- Multinomial Naive Bayes Classifier

## Project Structure
```text
Email-Spam-Detection/
│
├── dataset/
│   └── spam.csv
├── model/
│   └── spam_detector.pkl
├── train.py
├── predict.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Features
- Text message classification
- Spam and non-spam detection
- Text preprocessing using TF-IDF
- Machine Learning model training
- Prediction on new messages
- Saved trained model for future predictions

## Installation

Clone the repository:

```bash
git clone https://github.com/Hariom6300/Email-Spam-Detection.git
```

Navigate to the project folder:

```bash
cd Email-Spam-Detection
```

Install required libraries:

```bash
pip install -r requirements.txt
```

## Run the Project

First, train the model:

```bash
python train.py
```

Then run the prediction system:

```bash
python predict.py
```

## Dataset
The project uses the SMS Spam Collection dataset containing messages labelled as:
- **Ham:** Legitimate messages.
- **Spam:** Unwanted or promotional messages.

## Future Improvements
- Build a web interface using Flask or Streamlit.
- Improve model accuracy through experimentation.
- Test additional machine learning algorithms.
- Deploy the model as a web application.

## Author
**Hariomsinh Solanki**

GitHub: [Hariom6300](https://github.com/Hariom6300)