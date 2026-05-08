# Required Packages: pandas, scikit-learn
# Install via: pip install pandas scikit-learn

import pandas as pd
import re
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report

def clean_text(text):
    text = re.sub(r'@[A-Za-z0-9]+', '', text) # Remove @mentions
    text = re.sub(r'#', '', text) # Remove hashtags
    text = re.sub(r'RT[\s]+', '', text) # Remove RT
    text = re.sub(r'https?:\/\/\S+', '', text) # Remove hyperlinks
    return text.lower()

def main():
    # 1. Load the dataset from a stable mirror
    url = "https://raw.githubusercontent.com/t-davidson/hate-speech-and-offensive-language/master/data/labeled_data.csv"
    try:
        print("Downloading Twitter dataset...")
        # This dataset uses slightly different column names (class 0: hate, 1: offensive, 2: neither)
        df = pd.read_csv(url)
        print("Success! Dataset loaded.")
    except Exception as e:
        print(f"Link failed: {e}")
        return

    # 2. Clean the Tweets
    df['tweet'] = df['tweet'].apply(clean_text)

    # 3. Define Features and Target
    # In this dataset, we'll consider class 0 as "Hate Speech"
    X = df['tweet']
    y = df['class'].apply(lambda x: 1 if x == 0 else 0) # 1 for Hate, 0 for Not Hate

    # 4. Split and Vectorize
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Convert text to numbers using TF-IDF
    tfidf = TfidfVectorizer(stop_words='english', max_df=0.7)
    X_train_tfidf = tfidf.fit_transform(X_train)
    X_test_tfidf = tfidf.transform(X_test)

    # 5. Train Model
    model = LogisticRegression()
    model.fit(X_train_tfidf, y_train)

    # 6. Evaluate
    predictions = model.predict(X_test_tfidf)
    print("\n--- Sentiment Analysis Report ---")
    print(classification_report(y_test, predictions, target_names=['Normal', 'Hate Speech']))

    # 7. Test a custom tweet
    sample_tweet = ["I love spending time in the park!"]
    sample_tfidf = tfidf.transform(sample_tweet)
    result = model.predict(sample_tfidf)
    print(f"Sample Test: '{sample_tweet[0]}' -> {'Hate Speech' if result[0]==1 else 'Normal'}")

if __name__ == "__main__":
    main()