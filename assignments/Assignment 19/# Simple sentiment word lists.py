# Simple sentiment word lists
positive_words = {"good", "great", "amazing", "awesome", "excellent", "love"}
negative_words = {"bad", "worst", "boring", "terrible", "awful", "hate"}

# Function to analyze sentiment
def analyze_sentiment(review):
    review = review.lower().split()
    
    pos_count = sum(1 for word in review if word in positive_words)
    neg_count = sum(1 for word in review if word in negative_words)
    
    if pos_count > neg_count:
        return "Positive"
    elif neg_count > pos_count:
        return "Negative"
    else:
        return "Neutral"

# Test on 5 reviews
reviews = [
    "This movie was amazing and awesome",
    "The film was boring and terrible",
    "It was a good movie but a bit long",
    "Worst movie I have ever seen",
    "The movie was okay not great not bad"
]

for r in reviews:
    print(f"Review: {r}")
    print("Sentiment:", analyze_sentiment(r))
    print()