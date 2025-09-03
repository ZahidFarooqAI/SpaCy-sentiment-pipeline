import spacy
from spacy.language import Language
from spacy.tokens import Doc

# Create blank English pipeline
nlp = spacy.blank("en")

# Add custom extension for sentiment
if not Doc.has_extension("sentiment"):
    Doc.set_extension("sentiment", default="neutral")

# Define custom sentiment component
@Language.component("sentiment_component")
def sentiment_component(doc):
    positive_words = {"good", "great", "excellent", "happy", "love"}
    negative_words = {"bad", "terrible", "awful", "sad", "hate"}

    pos_count = sum(token.text.lower() in positive_words for token in doc)
    neg_count = sum(token.text.lower() in negative_words for token in doc)

    if pos_count > neg_count:
        doc._.sentiment = "positive"
    elif neg_count > pos_count:
        doc._.sentiment = "negative"
    else:
        doc._.sentiment = "neutral"

    return doc

# Add component to pipeline
nlp.add_pipe("sentiment_component", last=True)

# Function to analyze text
def analyze_sentiment(text: str) -> str:
    doc = nlp(text)
    return doc._.sentiment
