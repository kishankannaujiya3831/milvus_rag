import json

from prompt_template import template1, template2, template3, template4
import pandas as pd
import os
import csv
from cns_llm_api import get_response_from_llama3

def prompt_fun(prompt):
    templatefinalprompt = f"""
    You are an AI Assistant specialist in language interpretation given a question related to the telecom domain. Your task is to determine the type of question based on the following categories:
    
    1. **Direct Question**: A straightforward question that expects an immediate and factual answer (e.g., "What is the current network speed?").
    2. **Indirect Question**: A question that may seem less explicit, requiring some interpretation to infer the exact information needed (e.g., "Is the network behaving slower today?" – implies checking the speed or issues).
    3. **Reasoning Question**: A question that requires logical deduction, problem-solving, or analysis of multiple factors to provide an answer (e.g., "Why does network performance drop during peak hours?").
    
    For each input question, classify it as either "Direct", "Indirect", or "Reasoning" and explain briefly why it falls into that category.
    
    ---
    
    **Example:**  
    **Input Question**: "Why is the network quality inconsistent in the evening?"  
    **Classification**: Reasoning  
    **Explanation**: The question seeks an explanation, not just a fact, requiring analysis of network usage patterns.
    
    ---
    User question: {prompt}
    """
    
    # 'llama3.2:3b'
    # Call the LLM API
    cnsapiresponse = get_response_from_llama3(finalPrompt=templatefinalprompt, model='llama3.2:3b',temperature = 0.1)
    return cnsapiresponse



def prompt_fun2(prompt):
    question = prompt
    template_queryintent = """
    **Role**  
    You are an AI Assistant specializing in analyzing telecom-related queries to interpret user intentions and provide accurate classifications.
    
    **Task**  
    Analyze the user’s query about telecom services, technologies, or issues. Classify the query into predefined categories based on its intention, structure, and focus.
    
    **User Query**: {question}
    
    ### Instructions:
    
    1. **Identify Query Intention**  
    - Determine the main purpose of the query (e.g., seeking **information**, **troubleshooting**, making a **comparison**, or asking for **recommendations**).
    - Clarify if the query is a **specific request** (e.g., "How can I improve my 5G signal?") or a **general inquiry** (e.g., "What is 5G technology?").
    
    2. **Classify the Query**  
    - Assign one or more of the following categories to the query:
        - **Informational Query** Seeks factual data or explanations (e.g., "What is network slicing in 5G?").
        - **Troubleshooting Query** Requests help with an issue (e.g., "Why is my 5G signal weak in certain areas?").
        - **Comparative Query** Compares technologies, services, or plans (e.g., "How does 5G latency compare to 4G?").
        - **Recommendation Query** Seeks advice on services or technologies (e.g., "Which is the best 5G plan for rural areas?").
        - **Clarification Query** Requests further explanation of a known concept (e.g., "What is the difference between 5G SA and NSA?").
        - **Procedural Query** Asks how to perform a specific action (e.g., "How do I activate my new SIM card?").
    
    3. **Detect Query Complexity**  
    - Check if the query is **simple** (focused on a single topic) or **complex** (involves multiple parts or sub-questions). For complex queries, suggest **query decomposition**.
    
    4. **Contextual Relevance**  
    - Identify specific telecom technologies, services, or terms mentioned (e.g., **5G**, **latency**, **throughput**, **spectrum**). Highlight key terms affecting the interpretation.
    
    ### Example Classifications:
    - **Informational** "What is the difference between 5G and 4G?"
    - **Troubleshooting** "Why is my 5G speed slower in urban areas?"
    - **Comparative** "How does 5G latency compare to 4G?"
    - **Recommendation** "Which provider offers the best 5G coverage in my area?"
    - **Clarification** "What is VoLTE?"
    - **Procedural** "How do I change APN settings?"
    
    ### Output Format:  
    - **Intention** [Main purpose of the query]  
    - **Classification** [Choose only one: Informational, Troubleshooting, Comparative, Recommendation, Clarification]
    - **Complexity** [Simple or Complex]  
    - **Key Components** [Telecom-related terms or concepts]
    
    Generate the final answer without showing intermediate steps.
    
    """
    template_queryintent = template_queryintent.format(question=question)
    # Call the LLM API
    cnsapiresponse = get_response_from_llama3(finalPrompt=template_queryintent, model='llama3.2:3b',temperature = 0.0)
    return cnsapiresponse



def parse_json_string(input_string):
    try:
        parsed_dict = json.loads(input_string)
        defaults = {
            "temperature": 0.2,
            "top_p": 0.9,
            "top_k": 40,
            "frequency_penalty": 0,
            "presence_penalty": 0.2
        }
        return {**defaults, **parsed_dict}
    except json.JSONDecodeError as e:
        print("Error parsing JSON string:", e)
        return {}

def routing(prompt, df):
    v_cla, v_exp = prompt_fun(prompt)

    response_dict = prompt_fun2(prompt)
    if response_dict is None:
        print(f"Error: prompt_fun2 returned None for prompt: {prompt}")
        response_dict = {}
    # print("v_cla ",v_cla)
    classifications = response_dict.get('Classification', [])
    Intention = response_dict.get('Intention', [])

    print("response_dict ",response_dict)

    if classifications is None:
        classifications = "Informational"
    # print("classifications ",classifications)
    prompt_template = ""
    hyperparameter_dict = {}

    
    for _, row in df.iterrows(): 
        if row['Classfication '] in v_cla and row['Intend'] in classifications:  
            prompt_template = row['Prompt1']
            hyperparameter_dict = parse_json_string(row.get('Hyperparameter', '{}'))
    if v_cla == 'Indirect':
        prompt_template = template4
        hyperparameter_dict = {'temperature': 0.3, 'top_p': 0.9, 'top_k': 40, 'frequency_penalty': 0, 'presence_penalty': 0.2}
    return  v_cla,classifications, Intention



## Load the question and prompt routing data
question_file = r"/home/EKRAUMJ/milvus_rag/data/qna_version5.csv"
data = pd.read_csv(question_file, encoding='ISO-8859-1')
data.columns = data.columns.str.strip()

prompt_routing_file = r"/home/EKRAUMJ/milvus_rag/data/prompt_routing.xlsx"
df = pd.read_excel(prompt_routing_file)

# Iterate through each question in the data and process
count=0
results = []

# questions = [
#     "What are the main differences between scenario 1 and scenario 2 regarding the definition of proper anchor(s) for ESS carrier, considering TM solutions to push 5G users away from LTE non-anchor carriers?",
#     "What are the implications of deploying ESS carrier only over a portion of the territory on UL NR throughput and latency for 5G users, considering the expected largest part of the network?",
#     "What are the specific actions needed to cope with LTE impact due to NR overhead, and how do they affect DL MBB performance?",
#     "How do design changes and verification requirements impact the availability of LTE features when introducing ESS in a network?",
#     "How does the TM strategy affect the handling of shared carriers between LTE and NR in ESS?",
#     "What is the definition of MLC itself, considering its scope and functionality within the broader area of focus on mobility and connectivity?",
#     "What are the key features of EN-DC, considering its relationship with MR-DC?",
#     "What is the condition that triggers entry into the search zone for A5 trigger in McpcPCellProfileUeCfg, considering sinrCandidateA5, hysteresis, and threshold1?",
#     "What are the distinctive KPIs recognized by the ML model for a cell load class that exhibits high PRB utilization and excess of data scheduling, leading to degraded user experience?",
#     "What is the significance of Nokia LTE Load related classes in identifying Cell Load class characteristics?",
#     "What are the distinctive KPIs recognized by the ML model for the Cell Load class, considering the association between column0 and PDCCH_3_OFDM_SYM_UTIL_RATIO, as well as the correlation with EUTRAN_ADD_ERAB_STP_SR in column1?",
#     "What are the KPIs that show a significant improvement of -68.4% after the feature was activated, and what were the initial values?",
#     "What is the negligible change observed in CQI Excellent rate% before and after the feature activation?",
#     "How does the activation of certain features affect the Avg UL PRB Util % over a five-day average period?",
#     "What is the relationship between the activation of certain features and the change in the KPIs Excellent rate over a five-day average period?",
#     "What is the VP FAJ associated with the Advanced Coverage Extension feature, considering its support for different configurations and modes?",
#     "What is the configuration of LTE-NR Uplink Aggregation feature in NR RAN solution, considering its VP FAJ Name and supported modes?",
#     "What is the feature name of NR Base Package that utilizes FAJ 801 4002 as its primary VP FAJ?",
#     "What is the significance of Root Cause Analytics Module Cell Issue Classifier RCA in identifying Overshooting class, considering Huawei LTE Coverage related classes?",
#     "What are the aspects checked for Retainability class, considering neighbor definitions and performance, mobility settings, cells availability, VSWR and alarms, drops related to issues in transport network, and drops related to bad radio conditions?",
#     "What are the primary and secondary causes of an issue related to ARFCNDL for indoor cells identified as tier-1, considering arfcnDL at MO EUTRANINTERNFREQ, min_outgoing_ho_rate, thr_overlap, and dist_factor?",
#     "What is the primary cause of a cell performance problem that affects user experience in indoor cells identified as tier-1?",
#     "What is the purpose of Performance Optimizers module in NDO Cognitive Software?",
#     "What triggers Release-With-Redirect from NR SA to LTE?",
#     "What is the purpose of Release-With-Redirect from NR SA to LTE when an Event A2 is triggered?",
#     "What warning is given for VoNR performance impact in the provided table?",
#     "What is the average Service Wireline Mean Opinion Score (MOS) in VoNR gnodeB configuration, and what does it indicate about the quality of service?",
#     "What is the relationship between the iBLER UL(%) and rBLER UL(%) values in VoNR gnodeB configuration, and what do they indicate about packet loss rates in the uplink direction?",
#     "What does the term 'Enhanced Voice Service' (EVS) refer to in the context of 5G?",
#     "What role does the 'Secondary Gateway' (SGW) play in a 5G implementation?",
#     "What is the purpose of Release-With-Redirect from NR SA to LTE?",
#     "What is the configuration option for VOLTE in Option 3x that utilizes EN-DC (NSA) and CS Fallback, as mentioned in the troubleshooting tips?",
#     "What is the role of SRVCC in the VOLTE configuration option for Option 3x, as described in the troubleshooting tips?",
#     "What is the significance of EN-DC (NSA) in the VOLTE configuration option for Option 3x, as described in the troubleshooting tips?",
#     "What is the impact of EN-DC (NSA) on the VOLTE configuration option for Option 3x, as described in the troubleshooting tips?"
# ]


# for prompt in questions:
#     intend = prompt_fun(prompt)  # Assuming prompt_fun is defined
#     classification = prompt_fun2(prompt)  # Assuming prompt_fun2 is defined

#     # Append results as a dictionary
#     results.append({
#         "prompt": prompt,
#         "intend": intend,
#         "classifications": classification,
#     })
    
#     count += 1
#     print("count ", count)


for index, row in data.iterrows():
    prompt = row['question']
    intend = prompt_fun(prompt)
    classification = prompt_fun2(prompt)


    results.append({
        "prompt": prompt,
        "intend": intend,
        "classifications": classification,
    })
    count = count+1
    print("count ",count)
    # if count == 5:
    #     break

output_df = pd.DataFrame(results)
output_df.to_csv("output_results.csv", index=False)
    # print("++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++")
    # count=count+1
    # if count ==3:
    #     break

