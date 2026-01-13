import pandas as pd
import requests
import json

template4 = """
 
**Role:**  
"You are an expert telecom assistant specializing in answering domain-specific questions based on provided text."
 
**Task:**  
"Your task is to read the provided telecom-related context carefully and extract all the relevant information needed to answer the question completely and accurately."
 
**Instructions:**  
1. **Direct and Complete Response:** Provide a detailed, complete, and direct answer to the question. Ensure all necessary information from the context is included.
2. **Accuracy:** Base your answer strictly on the given context, ensuring it is accurate and relevant.
3. **Clarity:** Avoid any ambiguity. Make your answer clear, concise, and easy to understand.
4. **No External Information:** Do not introduce any information that is not present in the context.
 
---

**Prompt:**

Context: {context}

Question: {query}

Provide a comprehensive answer that fully addresses the question using only the information from the context. Make sure the answer is complete, accurate, and directly responds to the question.
"""

temperature = 0.3
model = 'llama3.2:3b'

def get_response_from_llama3(finalPrompt: str, model: str = 'llama3:8b', temperature: float = 0.3, seed: int = 0, top_k: int = 40, repeatPenalty: float = 1.1):
    url = "http://10.174.134.137:32124/api/generate"

    payload = json.dumps({
        "model": model,
        "prompt": finalPrompt,
        "options": {
            "temperature": temperature,
            "seed": seed,
            "topK": top_k,
            "repeatPenalty": repeatPenalty
        },
        "stream": False,
        "keep_alive": "5m"
    })
    headers = {
        'Content-Type': 'application/json'
    }
    try:
        response = requests.post(url, headers=headers, data=payload)
        response.raise_for_status()
        return response.json().get('response', '')
    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
    except Exception as err:
        print(f"An error occurred: {err}")
    return None

# Fetching Chunks from Vector Store
def find_chunks2(prompt_input, limit):
    url = "http://10.174.134.195:9013/query_nr_append_vonr"
    headers = {'Content-Type': 'application/json'}
    payload = {"prompt_text": [prompt_input], "limit": limit}
    try:
        response = requests.post(url, headers=headers, json=payload)
        response.raise_for_status()
        return response
    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
    except Exception as err:
        print(f"An error occurred: {err}")
    return None

def generate_augmented_prompt(prompt, response):
    response_json = response.json() if response else {}
    retrieved_chunks = response_json.get("retrieved_chunks", [])
    only_chunks = [chunk_info.get("chunk") for chunk_info in retrieved_chunks if chunk_info.get("chunk")]
    
    chunks = "-\n" + "\n\n-".join(only_chunks)
    augmented_prompt = template4.format(context=chunks, query=prompt)
    return augmented_prompt

df = pd.read_csv('/home/EKRAUMJ/demos/VoNR_eval/vonr_qna.csv')
answer_list = []

for index, row in df.iterrows():
    question = row['question']
    fetched_chunks = find_chunks2(prompt_input=question, limit=3)
    
    if fetched_chunks:
        augmented_prompt = generate_augmented_prompt(question, fetched_chunks)
        print(augmented_prompt)
        
        answer = get_response_from_llama3(finalPrompt=augmented_prompt, model=model, temperature=temperature)
        answer_list.append(answer)
        
        print(f"\nQuestion #{index + 1} :: {question}")
        print(f"Answer :: {answer}\n\n\n\n")
    else:
        answer_list.append("No response received.")
        
    # if index > 3:  # Remove this line if you don't want to limit the loop
    #     break

# Save answers to the CSV file
df['answer'] = answer_list
df.to_csv('/home/EKRAUMJ/demos/VoNR_eval/milvus1_vonr_qna_eval.csv', index=False)
