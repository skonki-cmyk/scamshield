import csv

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline


def load(path):
    with open(path, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    return [r["message"] for r in rows], [r["label"].strip().lower() for r in rows]


train_x, train_y = load("messages.csv")
test_x, test_y = load("test_messages.csv")

model = make_pipeline(TfidfVectorizer(), LogisticRegression())
model.fit(train_x, train_y)
predicted = model.predict(test_x)

pairs = list(zip(test_y, predicted))
print("Scams caught:", pairs.count(("scam", "scam")), "of", test_y.count("scam"))
print("Safe wrongly flagged:", pairs.count(("safe", "scam")), "of", test_y.count("safe"))
