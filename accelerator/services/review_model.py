from collections import Counter
import math, re

TRAIN = [
    ("fresh delicious food friendly service", "positive"),
    ("great meal excellent service", "positive"),
    ("tasty pizza quick friendly staff", "positive"),
    ("loved the fresh food", "positive"),
    ("cold food slow rude service", "negative"),
    ("terrible meal long wait", "negative"),
    ("bad pizza rude staff", "negative"),
    ("disappointed cold food", "negative"),
]

def tokens(text):
    return re.findall(r"[a-z0-9]+", text.lower())

class ReviewModel:
    def fit(self, rows):
        self.labels = sorted({label for _, label in rows})
        self.vocab = set()
        self.counts = {c: Counter() for c in self.labels}
        self.docs = Counter()
        for text, label in rows:
            words = tokens(text)
            self.vocab.update(words)
            self.counts[label].update(words)
            self.docs[label] += 1
        self.total = len(rows)
        return self

    def predict(self, text):
        words = [w for w in tokens(text) if w in self.vocab]
        if not words:
            return {"label": "abstain", "reason": "No known tokens"}
        scores = {}
        for c in self.labels:
            denominator = sum(self.counts[c].values()) + len(self.vocab)
            scores[c] = math.log(self.docs[c] / self.total) + sum(
                math.log((self.counts[c][w] + 1) / denominator)
                for w in words
            )
        best = max(scores, key=scores.get)
        return {"label": best, "log_scores": scores, "known_tokens": words}

if __name__ == "__main__":
    model = ReviewModel().fit(TRAIN)
    for text in ["friendly tasty meal", "cold rude service", "not good", "xyz"]:
        print(text, model.predict(text))
