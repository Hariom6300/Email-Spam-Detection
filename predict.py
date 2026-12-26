
import joblib

# Load trained model
model = joblib.load("model/spam_detector.pkl")

print("EMAIL SPAM DETECTION SYSTEM")

while True:
    message = input("\nEnter your message (or type exit): ")

    if message.lower() == "exit":
        break

    prediction = model.predict([message])[0]

    if prediction == 1:
        print("Result: SPAM EMAIL")
    else:
        print("Result: NOT SPAM")
