import requests
import pandas as pd

rag_ID= "RAG_2024_10_24_milvus_test_append(nr+vonr)"
# rag_name = "v5_milvus_collection_append(nr+vonr)"
rag_name = "v5_milvus_test_append(nr+vonr)"
rag_ui_sidebar_content = "This RAG is using Milvus Vector Store, and parent_heading search for Chunk fetching"
kbase = "Documents = nr_guideline and VoNR(append)"
chunk_method = "Chunking Method = Append"
chunk_version = "Chunk Version = 5"
metric = 'Metric-Type = COSINE'
index_type = "Index-Type = HNSW"
ranker = "Ranker = RRF"
embedder_used = "Embedder = bge_large_en_v1.5"
question_path = r"/home/EKRAUMJ/milvus_rag/data/VoNR_eval_questions.xlsx"
# Fetching Chunks Vector Store
def find_chunks(prompt_input):
    # url = "http://10.174.134.195:9016/query_nr_append"
    url = "http://10.174.134.195:9013/query_nr_append_vonr"
    headers = {
        'Content-Type': 'application/json'
    }
    payload = {
        "prompt_text": [prompt_input],
        "limit":5
    }
    
    response = requests.post(url, headers=headers, json=payload)
    # print(f'Response status : {response.status_code}\n')
    # print(f'Response : {response.json()}\n')
    return response

def isEvalQuestion(prompt):
    # Load the CSV file into a DataFrame
    question_file = r"/home/EKRAUMJ/milvus_rag/data/qna_version5.csv"
    df = pd.read_csv(question_file, encoding='ISO-8859-1')

    # Define the column to search and return
    search_column = 'question' 
    answer_column = 'ground_truth'

    # Perform the search
    result = df[df[search_column].str.contains(prompt, na=False)]

    # Check if any results were found
    if not result.empty:
        # Extract the corresponding values from the answer column
        # answers = result[answer_column].tolist()
        answer = result[answer_column].iloc[0]
        # print("Found answers:", answers)
        return answer
    else:
        # print(f"No entries found for '{prompt}' in column '{search_column}'.")
        return 0

if __name__=="__main__":
    print(isEvalQuestion("What is the modulation scheme used for uplink in NR?"))
