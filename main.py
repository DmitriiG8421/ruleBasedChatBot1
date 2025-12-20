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

    #Greetings
intents = {"greetings":{"patterns":dictionary_of_all_phrases["greetings"],"responses":["Hello","Hi","Hi there","Hello there","Hello, how are you?","Hi, how are you?","Nice to see you.","It’s nice to see you.","Hello, nice to see you."]},
    #farewells
           "farewells":{"patterns":dictionary_of_all_phrases["farewells"],"responses":["Goodbye","Bye","Bye-bye","See you","Take care","See you later","Have a good day","It was nice seeing you","Nice seeing you","Thanks, goodbye","Goodbye, take care","Have a great day","Enjoy the rest of your day","See you next time"]},
    #thank-you
           "thank-you":{"Patterns":dictionary_of_all_phrases["thanks"],"responses":["You're welcome", "No problem", "My pleasure", "Glad to help", "Anytime", "Not at all", "Happy to help", "Of course", "Don’t mention it", "Sure thing"]}
           }


for key,value in intents.items():
    print(key,"--->",value)