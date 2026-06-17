import string

# Simple stopwords list
stopwords = {"is", "the", "and", "a", "an", "in", "on", "at", "to", "for", "of"}

# Function to clean text
def clean_text(text):
    # 1. Lowercase
    text = text.lower()
    
    # 2. Remove punctuation
    text = text.translate(str.maketrans('', '', string.punctuation))
    
    # 3. Tokenization (split into words)
    words = text.split()
    
    # 4. Remove stopwords
    cleaned_words = [word for word in words if word not in stopwords]
    
    # Join back into sentence
    return " ".join(cleaned_words)

# Test the function
sample_text = "This is a sample sentence, and it is full of punctuation!"
cleaned = clean_text(sample_text)

print("Original:", sample_text)
print("Cleaned:", cleaned)