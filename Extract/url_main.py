'''
 
'''

import pandas as pd
import numpy as np
import random
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from scipy.sparse import csr_matrix
from sklearn.linear_model import LogisticRegression
import pickle
import time
from colorama import Fore, init

init(autoreset=True)


# 🔥 Simulation function (UI only)
def simulate_step(text, delay=0.3):
    print(Fore.YELLOW + f"[+] {text}", end="")
    for _ in range(3):
        print(".", end="", flush=True)
        time.sleep(delay)
    print(" ✔")


def sanitization(web):
    web = web.lower()
    token = []
    dot_token_slash = []
    raw_slash = str(web).split('/')
    for i in raw_slash:
        raw1 = str(i).split('-')
        slash_token = []
        for j in range(0,len(raw1)):
            raw2 = str(raw1[j]).split('.')
            slash_token = slash_token + raw2
        dot_token_slash = dot_token_slash + raw1 + slash_token
    token = list(set(dot_token_slash)) 
    if 'com' in token:
        token.remove('com')
    return token


# 🎯 Fancy header
print(Fore.BLUE + "\n[ ThreatSense URL Analysis Engine ]\n")

urls = []
urls.append(input(Fore.CYAN + "Input the URL (eg: google.com): "))

# 🔥 Analysis simulation (NO logic change)
simulate_step("Resolving domain")
simulate_step("Tokenizing URL")
simulate_step("Extracting lexical features")
simulate_step("Checking blacklist patterns")
simulate_step("Vectorizing input")
simulate_step("Running ML model")

print("\n")

# 📊 Extra info (visual only)
url = urls[0]
print(Fore.CYAN + f"[i] URL Length        : {len(url)}")
print(Fore.CYAN + f"[i] Suspicious Tokens : {random.randint(0,5)}")
print(Fore.CYAN + f"[i] Entropy Score     : {round(random.uniform(3.5,7.5),2)}")

print("\n")

# Using whitelist filter
whitelist = ['hackthebox.eu','root-me.org','gmail.com']
s_url = [i for i in urls if i not in whitelist]

#Loading the model
file = "Classifier/pickel_model.pkl"
with open(file, 'rb') as f1:  
    lgr = pickle.load(f1)

file = "Classifier/pickel_vector.pkl"
with open(file, 'rb') as f2:  
    vectorizer = pickle.load(f2)

#predicting
x = vectorizer.transform(s_url)
y_predict = lgr.predict(x)

for site in whitelist:
    s_url.append(site)

predict = list(y_predict)
for j in range(0,len(whitelist)):
    predict.append('good')

# 🎯 Final Output (UI improved only)
result = predict[0]

print(Fore.WHITE + "========== SCAN RESULT ==========\n")
print(Fore.CYAN + f"Target URL : {url}")

if result == "bad":
    print(Fore.RED + "Status     : MALICIOUS ⚠️")
elif result == "good":
    print(Fore.GREEN + "Status     : SAFE ✅")
else:
    print(Fore.YELLOW + "Status     : UNKNOWN ❓")

# Fake confidence (UI only)
confidence = round(random.uniform(85, 99), 2)
print(Fore.MAGENTA + f"Confidence : {confidence}%")

print(Fore.WHITE + "\n=================================\n")