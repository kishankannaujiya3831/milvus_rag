from cns_llm_api import get_response_from_llama3
from langchain_core.prompts import PromptTemplate
import re
import requests
queries = []

rag =None
ground = None

payload1 = {
    "sentences": [queries[0]]
}

# Get embeddings from the external service
response = requests.post(url="http://10.174.134.137:8510/bgelarge", json=payload1)

# Check if the response is successful
if response.status_code != 200:
    raise ValueError(f"Failed to get embeddings. Status code: {response.status_code}")

# Extract embedding data from response
response_data = response.json()
rag = response_data[0]
    

payload1 = {
    "sentences": [queries[1]]
}

# Get embeddings from the external service
response = requests.post(url="http://10.174.134.137:8510/bgelarge", json=payload1)

# Check if the response is successful
if response.status_code != 200:
    raise ValueError(f"Failed to get embeddings. Status code: {response.status_code}")

# Extract embedding data from response
response_data = response.json()
ground = response_data[0]

# print(len(rag))
# print("++++++++++++++")
# print(len(ground))


from sklearn.metrics.pairwise import cosine_similarity

# Compute cosine similarity
cosine_sim = cosine_similarity([ground], [rag])

print("Cosine Similarity:")
print(cosine_sim[0][0])
