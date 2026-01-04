import nltk
import string
from nltk.stem import WordNetLemmatizer
from nltk.corpus import stopwords

# Download required NLP data (first time only)
nltk.download('punkt')
nltk.download('punkt_tab')   
nltk.download('wordnet')
nltk.download('stopwords')


lemmatizer = WordNetLemmatizer()

def clean_text(text):
    """
    Cleans and preprocesses input text
    """
    # convert to lowercase
    text = text.lower()

    # tokenize text
    tokens = nltk.word_tokenize(text)

    # remove punctuation
    tokens = [t for t in tokens if t not in string.punctuation]

    # remove stopwords and lemmatize
    tokens = [
        lemmatizer.lemmatize(t)
        for t in tokens
        if t not in stopwords.words('english')
    ]

    return " ".join(tokens)


# testing the function
if __name__ == "__main__":
    print(clean_text("Hello!!! How are YOU today?"))
