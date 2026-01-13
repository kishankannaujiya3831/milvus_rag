import requests
import json
# from prompt_template import queryRewriteTemplate
def get_response_from_llama3(finalPrompt: str, model: str = 'llama3.2:3b', temperature: float = 0.3, seed: int = 0,top_k: int = 40, repeatPenalty: float = 1.1 ):

    url = "http://10.174.134.137:32124/api/generate"
    
    payload = json.dumps({
        "model": model,
        "prompt": finalPrompt,
        "options": {
        "temperature": temperature,
        "seed": seed,
        "topK": top_k,
        "repeatPenalty": repeatPenalty},
        "stream": False,
        "keep_alive": "5m"

    })
    headers = {
    'Content-Type': 'application/json'
    }
    try:
        response = requests.request("POST", url, headers=headers, data=payload)
        response.raise_for_status()  # This will raise an HTTPError if the HTTP request returned an unsuccessful status code
        response_text = response.json()['response']
        return response_text
    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")  # HTTP error
    except Exception as err:
        print(f"An error occurred: {err}")  # Other errors
    return None

# def get_rewritten_query(userPrompt):
#     prompt = queryRewriteTemplate.format(question=userPrompt)
#     # print(prompt)
#     response = get_response_from_llama3(finalPrompt=prompt)
#     # print(response)
#     response = json.loads(response)
#     firstKey = next(iter(response))
#     return prompt, response.get(firstKey)



# Example usage of the function
if __name__=="__main__":
    # model = 'llama3:8b'
    finalPrompt = 'What is the improvement seen in DL MCS, SINR, and DL throughputs when using an un-shifted PCI plan for LTE?'
    # response = get_response_from_llama3(finalPrompt=finalPrompt, model=model)
    # if response:
    #     print("Response from llama3 model:", response)
    print(get_rewritten_query(finalPrompt))
