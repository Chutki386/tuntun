import math
docs = ["Good boy", "Good girl", "Boy girl good"]
word = input("Enter a word: ").lower()
n = len(docs)
def mapper_tf(doc):
    words = doc.lower().split()
    return words.count(word), len(words)
tf_values = []
for doc in docs:
    count, total = mapper_tf(doc)
    tf_values.append(count / total)
def mapper_df(doc):
    return 1 if word in doc.lower().split() else 0
df = sum(mapper_df(doc) for doc in docs)
idf = math.log10(n / df) if df > 0 else 0
tfidf_values = [tf * idf for tf in tf_values]
print("TF Term Frequency:", tf_values)
print("DF:", df)
print("IDF:", idf)
print("TFIDF:", tfidf_values)
