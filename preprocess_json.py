# reads chunks and convert them into vectors
import requests
import os
import json
import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
import joblib

def create_embeddings(text_list):
    # note: read ollama's docs https://github.com/ollama/ollama/blob/main/docs/api.md#generate-embeddings
    r = requests.post("http://localhost:11434/api/embed", json = {
        "model": "bge-m3",             # * Use model bge-m3(locally) of Ollama and convert input(list)
        "input": text_list             # * to embedding
    })

    embedding = r.json()['embeddings'] # dictionery with multiple keys

    return embedding

my_dicts = [] # * list of all dicts chunks
chunk_id = 0 # * id for each embedding/chunk
path = os.listdir('new_transcripts')
for json_file in path:
    with open(f"new_transcripts/{json_file}", 'r', encoding="utf-8") as f:
        chunks = json.load(f)['segments']
    print(f"Creating Embeddings for {json_file[:-5]}")
    embeddings = create_embeddings([c['text'] for c in chunks]) # * list instead of single text at a time, for speed
    for i, chunk in enumerate(chunks):
        chunk['chunk_id'] = chunk_id
        chunk['embedding'] = embeddings[i]
        chunk_id += 1
        my_dicts.append(chunk)


df = pd.DataFrame.from_records(my_dicts)
# * save this dataframe 
joblib.dump(df, "embedding.joblib")
