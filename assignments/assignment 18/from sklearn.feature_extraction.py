from sklearn.feature_extraction.text import TfidfVectorizer

# 5 sample documents
docs = [
    "machine learning is powerful",
    "machine learning and data science",
    "data science is interesting",
    "python is used in machine learning",
    "python and data science are popular"
]

# Apply TF-IDF
vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(docs)

# Get feature names (words)
features = vectorizer.get_feature_names_out()

# Convert to array
tfidf_array = tfidf_matrix.toarray()

# Print top keywords for each document
for i, doc in enumerate(tfidf_array):
    print(f"\nDocument {i+1}:")
    
    # Get top 3 words
    top_indices = doc.argsort()[-3:][::-1]
    
    for index in top_indices:
        print(features[index], ":", round(doc[index], 2))