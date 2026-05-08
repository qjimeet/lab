# Required Packages: pandas, scikit-learn
# Install via: pip install pandas scikit-learn

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

def main():
    # 1. Load the dataset
    url = "https://raw.githubusercontent.com/jbrownlee/Datasets/master/pima-indians-diabetes.data.csv"
    names = ["preg", "plas", "pres", "skin", "test", "mass", "pedi", "age", "class"]
    df = pd.read_csv(url, names=names)

    # 2. Split into Training and Test datasets
    X = df.drop("class", axis=1)  # Features
    y = df["class"]  # Target variable
    
    # Splitting: 80% Training, 20% Testing
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42
    )

    # 3. Summarize properties and Train the Model
    # GaussianNB assumes that the features follow a normal distribution
    model = GaussianNB()
    model.fit(X_train, y_train)

    # 4. Classify samples and Make Predictions
    y_pred = model.predict(X_test)

    # Display Results
    print("--- Model Evaluation ---")
    print(f"Accuracy Score: {accuracy_score(y_test, y_pred):.2%}")
    print("\n--- Classification Report ---")
    print(classification_report(y_test, y_pred))

    # Displaying Summary of Training Data (Means for each class)
    print("\n--- Summarized Training Dataset (Means by Class) ---")
    summary = X_train.groupby(y_train).mean()
    print(summary)

if __name__ == "__main__":
    main()
