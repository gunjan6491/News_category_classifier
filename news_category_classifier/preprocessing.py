import pandas as pd 
import numpy as np 
import re
from bs4 import BeautifulSoup
import string 
import emoji 
import joblib

from sklearn.compose import ColumnTransformer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.svm import LinearSVC
from sklearn.metrics import accuracy_score , confusion_matrix, classification_report
from sklearn.preprocessing import MinMaxScaler

import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

nltk.download('stopwords')
nltk.download('punkt_tab')


def remove_html(text):
    soup=BeautifulSoup(text,"html.parser")
    return soup.get_text()

def replace_url(text):
    url_pattern = r'https?://\S+|www\.\S+'
    return re.sub(url_pattern, 'URL', text)

exclude=string.punctuation

def remove_punc(text):
    return text.translate(str.maketrans("","",exclude))

def replace_emoji(text):
    return emoji.demojize(text)

stop_words=set(stopwords.words("english"))
stop_words.difference_update({"not", "no", "against"})

def remove_stopwords(text):
    words=text.split()
    filtered_words=[word for word in words if word not in stop_words]
    return " ".join(filtered_words)

def tokenize_text(text):
    return word_tokenize(text)

def text_preprocessing(text):
    text=text.lower()
    text=remove_html(text)
    text=replace_url(text)
    text=remove_punc(text)
    text=replace_emoji(text)
    text=remove_stopwords(text)
    text=tokenize_text(text)

    return " ".join(text)
