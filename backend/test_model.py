import joblib

# Load the trained model
model = joblib.load("training_model.pkl")

# Test URLs
urls = [
    "https://example.com",
    "http://xss.test/page?msg=<script>alert(1)</script>",
    "http://vulnerable.test/search?q=' OR '1'='1'",
]

# Reshape input to 2D array
for url in urls:
    prediction = model.predict([[url]])[0]  # <-- NOTE double brackets [[url]]
    print(f"{url} -> {prediction}")

