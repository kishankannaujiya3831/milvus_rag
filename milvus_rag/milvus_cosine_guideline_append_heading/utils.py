# import requests



# rag_name = "Milvus cosine for append with heading "
# ID  = "RAG_08-17-2024_Milvus_DenseVector_5GGuidelinesAppend"
# rag_ui_sidebar_content = "This RAG is using Milvus Vector Store, and Hybrid Search for Chunk fetching"
# kbase = "Documents = NR_RF_Tuning_heading_append_chunk"
# chunk_method = "Chunking Method = Semantic"
# metric = 'Metric-Type = COSINE '
# index_type = "Index-Type = HNSW"
# ranker = "Ranker = RRF RANKER"
# similarity_search = "similarity_search = COSINE"
# embedder_used = "Embedder = sentence-transformers/all-MiniLM-L6-v2"
# embedding_dimension = "embedding_dimension = 384"

# METRICS_URL = "http://10.174.134.137:8557/getRagMetrics"

# def send_metrics(ID, prompt, response, context, groundtruth=''):
#     # metrics UI API Call
#     payload = {
#         "ragname": ID,
#         "prompt": str(prompt).strip(),
#         "response": str(response).strip(),
#         "context": str(context).strip(),
#         "groundtruth": str(groundtruth).strip(),
#         "fetchallmetrics": True
#     }
#     url = METRICS_URL
#     headers = {
#         'api-key': 'prodMetricKey',
#         'Content-Type': 'application/json'
#     }
#     response = requests.post(url, json=payload, headers=headers)
#     print(f'Response status : {response}\n')
#     print(f'Response : {response.json()}\n')


# # Fetching Chunks Vector Store
# def find_chunks(prompt_input):
#     url = "http://10.174.134.195:9009/query_nr_append_heading"
#     headers = {
#         'Content-Type': 'application/json'
#     }
#     payload = {
#         # "collection": "nr_performanceguidelines_append",
#         "prompt_text": [prompt_input],
#         "limit":20
#     }
    
#     response = requests.post(url, headers=headers, json=payload)
#     print(f'Response status : {response.status_code}\n')
#     print(f'Response : {response.json()}\n')
#     return response




import requests



rag_name = "Milvus cosine for append with heading "
ID  = "RAG_08-17-2024_Milvus_DenseVector_5GGuidelinesAppend"
rag_ui_sidebar_content = "This RAG is using Milvus Vector Store, and Hybrid Search for Chunk fetching"
kbase = "Documents = NR_RF_Tuning_heading_append_chunk"
chunk_method = "Chunking Method = Semantic"
metric = 'Metric-Type = COSINE '
index_type = "Index-Type = HNSW"
ranker = "Ranker = RRF RANKER"
similarity_search = "similarity_search = COSINE"
embedder_used = "Embedder = sentence-transformers/all-MiniLM-L6-v2"
embedding_dimension = "embedding_dimension = 384"

METRICS_URL = "http://10.174.134.137:8557/getRagMetrics"

def send_metrics(ID, prompt, response, context, groundtruth=''):
    # metrics UI API Call
    payload = {
        "ragname": ID,
        "prompt": str(prompt).strip(),
        "response": str(response).strip(),
        "context": str(context).strip(),
        "groundtruth": str(groundtruth).strip(),
        "fetchallmetrics": True
    }
    url = METRICS_URL
    headers = {
        'api-key': 'prodMetricKey',
        'Content-Type': 'application/json'
    }
    response = requests.post(url, json=payload, headers=headers)
    print(f'Response status : {response}\n')
    print(f'Response : {response.json()}\n')


# Fetching Chunks Vector Store
def find_chunks(prompt_input):
    url = "http://10.174.134.195:9009/query_nr_append_heading"
    headers = {
        'Content-Type': 'application/json'
    }
    payload = {
        # "collection": "nr_performanceguidelines_append",
        "prompt_text": [prompt_input],
        "limit":20
    }
    
    response = requests.post(url, headers=headers, json=payload)
    print(f'Response status : {response.status_code}\n')
    print(f'Response : {response.json()}\n')
    return response