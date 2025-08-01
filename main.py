import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report
import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
import re

# Download necessary NLTK data (only needs to be done once)
try:
    stopwords.words('english')
except LookupError:
    nltk.download('stopwords')

try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

# 1. Data Preparation (Synthetic Data)
data = {
    'subject': [
        "Free iPhone 14!",
        "Important account update",
        "Meeting agenda for tomorrow",
        "Claim your prize now!",
        "Re: Project proposal",
        "Limited time offer",
        "Urgent: Password reset",
        "Team lunch next week",
        "Congratulations! You've won!",
        "Document for review"
    ],
    'body': [
        "You've been selected to receive a free iPhone 14! Click here to claim it now!",
        "Please update your account information to avoid suspension.",
        "Here's the agenda for our meeting tomorrow. Please review it beforehand.",
        "You're a winner! Claim your prize now before it's too late!",
        "Attached is the revised project proposal for your review.",
        "Limited time offer: Get 50% off on all items!",
        "Your password needs to be reset immediately. Click here to reset it.",
        "Let's plan a team lunch for next week. Any suggestions?",
        "Congratulations! You've won a lottery! Claim your prize now.",
        "Please review the attached document and provide your feedback."
    ],
    'sender': [
        "promotion@example.com",
        "security@bank.com",
        "john.doe@company.com",
        "rewards@winner.com",
        "jane.smith@company.com",
        "sales@discount.com",
        "admin@security.com",
        "peter.jones@company.com",
        "lottery@winner.com",
        "alice.brown@company.com"
    ],
    'is_spam': [1, 1, 0, 1, 0, 1, 1, 0, 1, 0]  # 1 for spam, 0 for not spam
}

df = pd.DataFrame(data)

# 2. Text Preprocessing
def preprocess_text(text):
    text = re.sub(r'[^\w\s]', '', text)  # Remove punctuation
    text = text.lower()  # Lowercase
    tokens = nltk.word_tokenize(text)  # Tokenization
    stop_words = set(stopwords.words('english'))
    tokens = [w for w in tokens if not w in stop_words]  # Remove stop words
    stemmer = PorterStemmer()
    tokens = [stemmer.stem(w) for w in tokens]  # Stemming
    return " ".join(tokens)

df['processed_text'] = df['subject'] + ' ' + df['body']
df['processed_text'] = df['processed_text'].apply(preprocess_text)

# 3. Feature Extraction (TF-IDF)
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(df['processed_text'])
y = df['is_spam']

# 4. Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 5. Model Training (Naive Bayes)
model = MultinomialNB()
model.fit(X_train, y_train)

# 6. Model Evaluation
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy}")
print(classification_report(y_test, y_pred))

# 7. Prediction Example (Optional - Demonstrates usage)
new_email = "You've won a free vacation! Click here to claim."
processed_new_email = preprocess_text(new_email)
new_email_vector = vectorizer.transform([processed_new_email])
prediction = model.predict(new_email_vector)[0]
print(f"Prediction for '{new_email}': {'Spam' if prediction == 1 else 'Not Spam'}")