import json
from first_classification import prompt_fun
from second_classification import prompt_fun2
from prompt_template import template1, template2, template3, template4
import pandas as pd
import os
import csv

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
    
    # print("response_dict ",response_dict)

    if classifications is None:
        classifications = "Informational"
    # print("classifications ",classifications)
    prompt_template = ""
    hyperparameter_dict = {}

    
    for _, row in df.iterrows(): 
        if row['Classfication '] in v_cla and row['Intend'] in classifications:  
            prompt_template = row['Prompt1']
            hyperparameter_dict = parse_json_string(row.get('Hyperparameter', '{}'))
            

    # if v_cla == 'Indirect':
    #     prompt_template = template4
    #     hyperparameter_dict = {'temperature': 0.3, 'top_p': 0.9, 'top_k': 40, 'frequency_penalty': 0, 'presence_penalty': 0.2}
    return prompt_template, hyperparameter_dict, v_cla,classifications



# ## Load the question and prompt routing data
# question_file = r"/home/EKRAUMJ/milvus_rag/data/qna_version5.csv"
# data = pd.read_csv(question_file, encoding='ISO-8859-1')
# data.columns = data.columns.str.strip()

# prompt_routing_file = r"/home/EKRAUMJ/milvus_rag/data/prompt_routing.xlsx"
# df = pd.read_excel(prompt_routing_file)

# # Iterate through each question in the data and process
# count=0
# for index, row in data.iterrows():
#     prompt = row['question']
#     prompt_template, hyperparameter_dict, v_cla=routing(prompt, df)
#     print("hyperparameter_dict ",hyperparameter_dict)
#     print("prompt_template ",prompt_template)
#     print("v_cla ",v_cla)
#     print("++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++")
#     count=count+1
#     if count ==15:
#         break


# prompt = "What is the impact of setting epsFbAtSessionSetup to INACTIVE on non-VoNR capable UE VoNR call establishment?"
# prompt = "What is the recommended setting for epsFbAtSessionSetup, and why is it important for VoNR call establishment?"
# prompt = "What is the impact of replacing McfbCellProfile.epsFbAtSessionSetup with McfbCellProfileUeCfg.epsFbAtSessionSetup on VoNR call establishment?"
# prompt_template, hyperparameter_dict, v_cla=routing(prompt, df)
# print("hyperparameter_dict ",hyperparameter_dict)
# print("prompt_template ",prompt_template)
# print("v_cla ",v_cla)


