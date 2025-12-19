import requests
import pandas as pd
from bs4 import BeautifulSoup
import sklearn
from sklearn.feature_extraction.text import TfidfVectorizer, CountVectorizer

urls = ["https://faruk-hasan.com/ai_resources/greetings.html","https://faruk-hasan.com/ai_resources/goodbyes.html","https://faruk-hasan.com/ai_resources/thanks.html"]

list_of_phrases_all= []
for url in urls:
    data = requests.get(url).text
    soup = BeautifulSoup(data, 'html.parser')
    phrases = soup.find_all('div', class_='container')
    list_of_phrases = []
    for phrase in phrases:
        for i in phrase.find_all('p'):
            list_of_phrases.append(i.text)
    list_of_phrases_all.append(list_of_phrases)


keys = ['greetings', 'farewells', 'thanks']
dictionary_of_all_phrases = dict(zip(keys, list_of_phrases_all))
print(dictionary_of_all_phrases)