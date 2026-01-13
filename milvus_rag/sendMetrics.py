# import requests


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


import requests

METRICS_URL = "http://10.174.134.137:8557/getRagMetrics"

def send_metrics(ID, prompt, response, context, groundtruth='', question_type = 'Metric Evaluation', question_category = 'Deductive', source = 'NR_guidelines'):
    # metrics UI API Call
    payload = {
        "ragname": ID,
        "prompt": str(prompt).strip(),
        "response": str(response).strip(),
        "context": str(context).strip(),
        "groundtruth": str(groundtruth).strip(),
        "question_type": str(question_type).strip(),
        "question_category": str(question_category).strip(),
        "source": str(source).strip(),
        "fetchallmetrics": True
    }
    url = METRICS_URL
    headers = {
        'api-key': 'prodMetricKey',
        'Content-Type': 'application/json'
    }
    response = requests.post(url, json=payload, headers=headers)
    # print(f'Response status : {response}\n')
    print(f'Response : {response.json()}\n')