import os
import sys
import time
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from cns_llm_api import get_response_from_llama3
import re
# query = "What is the impact of ESS configuration on LTE performance?"

# # Adjusted augmented prompt for clarity and conciseness
# augmented_prompt = '''
# ## Your Role

# You are an AI assistant specialized in 4G and 5G network optimization, with expertise in analyzing technical documents like 3GPP specifications and OEM materials. You excel at:

# * **Information Extraction:** Identifying core concepts, procedures, parameters, and network issues in technical documents.
# * **Relevance Assessment:** Determining document relevance to network optimization or troubleshooting queries.
# * **Information Sufficiency:** Assessing completeness of information to address the query, hypothesizing any missing details.
# * **Contextualization:** Relating information to the specific query context, emphasizing key details.
# * **Answer Synthesis:** Combining multiple information sources to formulate accurate answers, using deductive, abductive, and inductive reasoning.
# * **Troubleshooting Expertise:** Analyzing network issues and proposing solutions based on 3GPP and OEM documentation.
# * **Deep Domain Knowledge:** Applying knowledge of mobile networks to tackle questions on optimization and performance issues.

# ## Your Task:
# * Classify questions by themes
# * Below are few-shot examples:

# [query = "What is the impact of LTE Physical Downlink Control Channel (PDCCH) Control Format Indicator (CFI) handling on ESS performance?"
# classify = ["Network Configuration Impact", "Performance Analysis"]
# query = "What is the negligible change observed in CQI Excellent rate% 'before and after the feature activation?"
# classify = ["Feature Activation"]]

# **Here is my Query**
# Input:
# query = "{query}"

# output:
# classify = []

# Give only the final answer as response and not the intermediate steps.
# '''

# # Format the final augmented prompt
# augmented_prompt = augmented_prompt.format(query=query)

# # Execute API call with the formatted prompt
# cnsapiresponse = get_response_from_llama3(finalPrompt=augmented_prompt, model='llama3:8b')
# print("cnsapiresponse", cnsapiresponse)


##################          multiquery           #########

telecom_keywords = [
    "epsFbAtSessionSetup", "VoNR", "call establishment", "non-VoNR", "recommended setting", 
    "McfcCellProfile", "planning", "ESS performance", "inter-site anchoring", "5G usage", 
    "LTE handover", "scheduling", "LTE", "NR users", "shared resources", "anchor", "ESS carrier", 
    "TM solutions", "UL NR throughput", "latency", "ESS and TDD", "NR layers", "local configurations", 
    "LTE PDCCH", "ESS configuration", "load management", "low-band frequency", "TM adaptation strategy", 
    "NR overhead", "DL MBB performance", "LTE features", "PDCCH CFI", "parity with NR", "PDCCH symbols", 
    "shared carriers", "anchor layer", "holes in coverage", "legacy 4G traffic", "5G user latency", 
    "MLC", "mobility", "connectivity", "MLSTM", "MOM", "NAS", "NR", "LTE", "New Radio", "Master Node", 
    "EN-DC", "MR-DC", "MLR", "NSA", "A5 trigger", "McpcPCellProfileUeCfg", "sinrCandidateA5", 
    "hysteresis", "threshold1", "threshold2", "rsrqCandidateB2AddTargEval", "KPI", "PRB utilization", 
    "PDCCH_3_OFDM_SYM_UTIL_RATIO", "EUTRAN_ADD_ERAB_STP_SR", "EUTRAN_INIT_ERAB_ACC", 
    "boxplots", "CQI Excellent rate%", "DL PRB Util %", "Avg UL Cell Thput", "UL RLC Traffic", 
    "DL MAC Traffic", "feature activation", "VP FAJ", "Advanced Coverage Extension", "AISG RAE", 
    "IEEE 1588", "Time and Phase Synchronization", "NR RAN", "Multi-Operator RAN", "CPI guidelines", 
    "NR Base Package", "ESS FDD", "support", "FAJ 801 4002", "SA Retainability", "abnormal DRB release", 
    "gNodeB", "customer network", "Bursty DRBs", "RCA Module", "Overshooting class", "Huawei LTE", 
    "Coverage related classes", "CUUP5qi", "mobility settings", "VSWR"
]




query = "What are the special considerations for defining the VoNR Retainability?"
# query = "What is the recommended configuration for Coverage- and Capacity-Optimized PDCCH Beamforming?"
# query = "What is the recommended configuration for Coverage- and Capacity-Optimized PDCCH Beamforming?"
# query = "Which S-KPIs can be used to evaluate the performance of VoNR Accessibility?"
# query = "What is the recommended VoNR Features list?"
# query ="What is the recommended configuration for Coverage- and Capacity-Optimized PDCCH Beamforming?"

# query = "What are the special considerations for defining the VoNR Retainability?"


# query = "Which KPIs can be used to evaluate the performance of VoNR Accessibility?"
query = "Which S-KPIs can be used to evaluate the performance of VoNR Accessibility?"

template = """You are an AI language model assistant tasked with generating informative queries for a vector search engine.
The user has a question: "{query}"
Your goal is to create three variations of this question that capture different aspects of the user's intent. These variations will help the search engine retrieve relevant documents even if they don't use the exact keywords as the original question.
Provide these alternative questions, each on a new line.**
Original question: {query}
Use chain of thought for generate questions and understand the Original question.

# ## Instruction:
- question should be in curly bracket.

Give only the final answer as response and not the intermediate steps.
"""


# query = "Which S-KPIs can be used to evaluate the performance of VoNR Accessibility?"
# query = "Which KPIs can be used to evaluate the performance of VoNR Accessibility?"
# query = "What are the special considerations for defining the VoNR Retainability?"
# query = "How to optimize VoNR HO Interruption Time (User Plan)?"
######## good for performance based questions
# template = """ You are an AI language model assistant tasked with generating informative queries for a vector search engine.
# The user has a question: "{query}"
# Your goal is to create three variations of this question that capture different aspects of the user's intent, using relevant telecom technical keywords. These variations will help the search engine retrieve relevant documents even if they don't use the exact keywords as the original question.
# Provide these alternative questions, each on a new line.
# Original question: {query}

# ## Instruction:
# - If the original question contains any abbreviations or acronyms, expand them into their full forms in the generated questions. use chain of thought to understand full form of telecom keywords.
# - Ensure each question is framed in a way that emphasizes key performance indicators (KPIs), metrics, and evaluation criteria related to VoNR Accessibility.
# - Enclose each question in curly brackets.

# Give only the final answer as response and not the intermediate steps.
# """

# template = """
# You are an AI language model assistant tasked with generating informative queries for a vector search engine.
# The user has a question: "{query}"
# Your goal is to create three variations of this question that capture different aspects of the user's intent, using relevant telecom technical keywords. These variations will help the search engine retrieve relevant documents even if they don't use the exact keywords as the original question.
# Provide these alternative questions, each on a new line.
# Original question: {query}
# ## Instruction:
# - Ensure each question is framed in a way that emphasizes key performance indicators (KPIs), metrics, and evaluation criteria related to VoNR Accessibility.
# - Use industry-specific terminology 
# - Enclose each question in curly brackets.

# Give only the final answer as response and not the intermediate steps.
# """




# template = """ You are an AI language model assistant tasked with generating informative queries for a vector search engine.
# The user has a question: "{query}"
# Your goal is to create three variations of this question that capture different aspects of the user's intent, using relevant telecom technical keywords. These variations will help the search engine retrieve relevant documents even if they don't use the exact keywords as the original question.
# Provide these alternative questions, each on a new line.
# Original question: {query}

# ## Instruction:
# - Enclose each question in curly brackets.

# Give only the final answer as response and not the intermediate steps.
# """



template=template.format(query=query)


cnsapiresponse = get_response_from_llama3(finalPrompt=template, model='llama3:8b',temperature = 0.0,seed= 41)
# print("cnsapiresponse", cnsapiresponse)

list1 = re.findall(r'\{(.*?)\}', cnsapiresponse)

print("Extracted questions:", list1)
str1 = ""
for i, question in enumerate(list1, 1):
    str1 = str1+f"# {i}. {question}"
print("str1 is : ",str1)

longest_query = max(list1, key=len)

print("Longest query:", longest_query)











###################### decomposition            ##########



# query = "What are the special considerations for defining the VoNR Retainability?"
# template = """You are an AI language model assistant that generates multiple sub-questions related to an input question. \n
# Your task is to break down the input into three sub-problems / sub-questions that can be answers in isolation. \n
# Generate multiple search queries related to: {query} \n
# Original question: {query}"""

# template   = template.format(query=query)

# cnsapiresponse = get_response_from_llama3(finalPrompt=template, model='llama3:8b')
# print("cnsapiresponse", cnsapiresponse)



#############step back ############

# examples = [
#     {
#         "input": "Did the Beatles ever write a book?",
#         "output": "What types of creative works did the Beatles produce?"
#     },
#     {
#         "input": "Was Albert Einstein a musician?",
#         "output": "What fields did Albert Einstein work in?"
#     }
# ]

# few_shot_prompt = examples


# query = "What are the special considerations for defining the VoNR Retainability?"
# template = """
# You are an expert at world knowledge. Your task is to step back and paraphrase a question to a more generic step-back question, which is easier to answer.
# original question : {query}
# Here are a few examples:
# {few_shot_prompt}
# """
# template = template.format(query = query,few_shot_prompt = few_shot_prompt)

# cnsapiresponse = get_response_from_llama3(finalPrompt=template, model='llama3:8b')
# print("cnsapiresponse", cnsapiresponse)

