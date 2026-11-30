
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import yake

from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lsa import LsaSummarizer


# 1. Sentiment Analysis
def analyze_sentiment(text):

    analyzer = SentimentIntensityAnalyzer()

    scores = analyzer.polarity_scores(text)

    compound = scores["compound"]

    if compound >= 0.05:
        sentiment = "Positive"

    elif compound <= -0.05:
        sentiment = "Negative"

    else:
        sentiment = "Neutral"

    return sentiment


# 2. Keyword Extraction
def extract_keywords(text):

    extractor = yake.KeywordExtractor(
        lan="en",
        n=5
    )

    keywords = extractor.extract_keywords(text)

    return [keyword for keyword, score in keywords[:5]]


# 3. Text Summarization
def summarize_text(text):

    parser = PlaintextParser.from_string(
        text,
        Tokenizer("english")
    )

    summarizer = LsaSummarizer()

    summary = summarizer(parser.document, 2)

    return " ".join(str(sentence) for sentence in summary)
