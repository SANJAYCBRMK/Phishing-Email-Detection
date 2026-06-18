import joblib

model = joblib.load("phishing_model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

email = input("Enter Email Text: ")

email_vector = vectorizer.transform([email])

prediction = model.predict(email_vector)

if prediction[0] == 1:
    print("\n⚠ PHISHING EMAIL")
else:
    print("\n✓ SAFE EMAIL")