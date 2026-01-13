
from cns_llm_api import get_response_from_llama3
from langchain_core.prompts import PromptTemplate
import re


def extract_explanation(text):
    # Use regex to capture the explanation text after "**Explanation:**"
    # explanation_match = re.search(r'\*\*Explanation:\*\*\s*(.*)', text)
    # if explanation_match:
    #     return explanation_match.group(1).strip()
    # return ""

    explanation_match = re.search(r'''\*\*Explanation:\*\*\s*(.*)''', text, re.DOTALL)
    if explanation_match:
        return explanation_match.group(1).strip()
    return ""


# Function to classify the user query
def userqueryclassification(text):
    # Pattern to extract classification and explanation from the response
    # This is flexible since the response might not be structured with exact markers
    v_cla = ""
    v_exp = ""

    # Search for specific keywords for classification
    if 'indirect' in text.lower():
        v_cla = 'Indirect'
    elif 'direct' in text.lower():
        v_cla = 'Direct'
    elif 'reasoning' in text.lower():
        v_cla = 'Reasoning'

    # Extract explanation after the "because" or other possible explanation marker
    # explanation_match = re.search(r'((because|the reason is|this is due to).*)', text, re.IGNORECASE)
    explanation = extract_explanation(text)
    # print("Explanation ",explanation)
    return v_cla, explanation

# Function to generate the prompt and call the LLM API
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
    cnsapiresponse = get_response_from_llama3(finalPrompt=templatefinalprompt, model='llama3.2:3b',temperature = 0.3)
    
    v_cla, v_exp = userqueryclassification(cnsapiresponse)
    # print("v_cla ",v_cla)
    # print("v_exp ",v_exp)
    return v_cla,v_exp

# q1 = "What happens when epsFbAtSessionSetup is set to INACTIVE, and what impact does it have on VoNR call establishment?"
# v_cla,v_exp = prompt_fun(q1)
# print("v_cla ",v_cla)
# print("v_exp ",v_exp)

# Example usage

# path1 = r"/home/EKRAUMJ/milvus_rag/VDBs_evaluation_questions.csv"
# import pandas as pd
# df=pd.read_csv(path1)
# count=0
# for index,row in df.iterrows():
#     question = row['Question']
#     class_store = prompt_fun(question)
#     print(class_store)
#     print(count)
#     count=count+1

# from cns_llm_api import get_response_from_llama3
# from langchain_core.prompts import PromptTemplate
# from langchain_core.output_parsers import StrOutputParser

# # Define functions that handle the logic based on classification
# def fun1():
#     print("Executing fun1 for Direct Question")

# def fun2():
#     print("Executing fun2 for Reasoning Question")

# def fun3():
#     print("Executing fun3 for Indirect Question")

# # Define a function to route based on classification
# def route_to_function(classification):
#     if classification.lower() == "direct":
#         return fun1
#     elif classification.lower() == "reasoning":
#         return fun2
#     elif classification.lower() == "indirect":
#         return fun3
#     else:
#         return None

# # Define the prompt template without using `.format`
# llm_classification_chain ="""
# You are a AI Assistant specialist in language interpretation given a question related to the telecom domain. Your task is to determine the type of question based on the following categories:
 
# 1. **Direct Question**: A straightforward question that expects an immediate and factual answer (e.g., "What is the current network speed?").
# 2. **Indirect Question**: A question that may seem less explicit, requiring some interpretation to infer the exact information needed (e.g., "Is the network behaving slower today?" – implies checking the speed or issues).
# 3. **Reasoning Question**: A question that requires logical deduction, problem-solving, or analysis of multiple factors to provide an answer (e.g., "Why does network performance drop during peak hours?").
 
# For each input question, classify it as either "Direct", "Indirect", or "Reasoning" and explain briefly why it falls into that category.
 
# ---
 
# **Example:**  
# **Input Question**: "Why is the network quality inconsistent in the evening?"  
# **Classification**: Reasoning  
# **Explanation**: The question seeks an explanation, not just a fact, requiring analysis of network usage patterns.
 
# ---
# User question: {question}
# Context: {context}
# Answer:"""

# prompt= PromptTemplate.from_template(llm_classification_chain)
# # This function will take the user query and get the classification

# rag_chain = (
#     {"context": retriever,  "question": RunnablePassthrough()}
#     | prompt
#     | llm_model
#     | output_parser
# )
# rag_chain.invoke("How is the United States supporting Ukraine economically and militarily?")