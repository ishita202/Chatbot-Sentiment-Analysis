from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer 
from nltk.sentiment import SentimentIntensityAnalyzer
import nltk
import pandas as pd
import os
from datetime import datetime

# Define the model and prompt template
model = OllamaLLM(model="llama3")
template = """
Analyze the sentiment of the user's messages and provide a response.

Here is the conversation history:
{context}

Question: {question}

Answer:
"""
prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model

# Initialize VADER Sentiment Analyzer
analyzer = SentimentIntensityAnalyzer()

# Sentiment analysis function using VADER
nltk.download("vader_lexicon")
sia = SentimentIntensityAnalyzer()

def analyze_sentiment(message):
    scores = sia.polarity_scores(message)
    
    compound = scores['compound']  # Overall sentiment score
    pos = scores['pos']
    neg = scores['neg']
    neu = scores['neu']

    if compound >= 0.6:
        return "Strongly Positive 😀"
    elif compound <= -0.6:
        return "Anger 😡" if neg > 0.3 else "Negative"
    elif 0.2 < compound < 0.6:
        return "Positive  😊" if pos > 0.3 else "Optimistic 😊"
    elif -0.6 < compound < -0.2:
        return "Negative" if neg > 0.3 else "Disappointment 😔"
    else:
        return "Neutral 😐"

# Function to handle conversation
def get_response(context, user_input):
    sentiment = analyze_sentiment(user_input)  # Get detailed sentiment
    
    save_chat_to_csv(user_input, sentiment)

    
    emotion_prompt = f"The user seems to be feeling {sentiment}. Respond accordingly with empathy."

    try:
        response = chain.invoke({"context": f"{context}\n{emotion_prompt}", "question": user_input})
    except Exception as e:
        response = f"Error generating response: {e}"

    updated_context = f"{context}\nUser: {user_input}\nAI (Sentiment: {sentiment}): {response}"
    return response, sentiment, updated_context

# function to store chat history
def save_chat_to_csv(user_input, sentiment):
    file_path = "chat_history.csv"
    data = {"message": user_input, "sentiment": sentiment}
    df = pd.DataFrame([data])

    # Append new data if file exists
    if os.path.exists(file_path):
        df.to_csv(file_path, mode="a", header=False, index=False)
    else:
        df.to_csv(file_path, mode="w", header=True, index=False)
