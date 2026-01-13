import os
import sys
import time
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from cns_llm_api import get_response_from_llama3
import re

# template_routing = """You are an AI language model assistant tasked with categorizing telecom-related questions based on their intent. The user has provided several questions related to VoNR and network performance. Your goal is to classify each question into one or more of the following categories:

# 1. **Recommendation**: Questions that seek advice or best practices.
# 2. **Performance**: Questions focused on metrics, evaluations, or assessments of performance.
# 3. **Impact**: Questions that inquire about the effects or consequences of specific settings or configurations.
# 4. **Planning**: Questions related to strategies, simulations, or preparations for network performance.
# 5. **Technical Details**: Questions that ask for specific technical information or definitions.
# 6. **Definition**: Questions that require a clear explanation of terms or concepts or define.
# 7. **Formula**: Questions that seek mathematical expressions or calculations related to KPIs or performance metrics or define.
# 8. **Considerations**: Questions that focus on special aspects or factors to take into account when making decisions.


# ### Instructions:
# - Analyze each question carefully to determine its primary intent. use chain of thought for categories.
# - Assign one or more categories from the list above to each question based on its content.
# - Provide your classification in a clear format, indicating the question followed by its assigned category/categories.

# ### Input:
# 1. What happens when epsFbAtSessionSetup is set to INACTIVE, and what impact does it have on VoNR call establishment?
# 2. What is the impact of setting epsFbAtSessionSetup to INACTIVE on non-VoNR capable UE VoNR call establishment?
# 3. What is the recommended setting for epsFbAtSessionSetup, and why is it important for VoNR call establishment?
# 4. What is the impact of replacing McfbCellProfile.epsFbAtSessionSetup with McfbCellProfileUeCfg.epsFbAtSessionSetup on VoNR call establishment?
# 5. What are the essential aspects to consider in planning for ESS performance simulations?
# 6. What are the two main reasons why inter-site anchoring is a powerful tool in extending 5G usage?
# 7. "What are the special considerations for defining the VoNR Retainability?"
# ### Output Format:
# For each question, respond in the following format:
# - Question: [The original question]
# - Categories: [List of assigned categories, separated by commas]

# Give only the final answer as a response and not any intermediate steps.
# """

# template_routing = """You are an advanced question analysis assistant. Your task is to analyze and categorize questions based on specific attributes, considering multiple possible categories for each question. 

# **Steps to Follow for Each Question:**
# 1. **Identify the Question Type**: Consider if the question is asking for an explanation, a procedure, troubleshooting guidance, theoretical insight, best practices, comparison, or another type of inquiry. Assign all relevant types.
   
# 2. **Determine the Technical Focus**: Identify any technical topics within the question such as network architecture, protocols, hardware, software, optimization, security, performance metrics, or compliance. Include as many relevant topics as possible.
   
# 3. **Specify the Network Generation and Domain**: Identify if the question relates to specific network generations (4G, 5G, VoNR) and specific network domains (Core, RAN, Transport, Access).

# 4. **Suggest Related Concepts or Topics**: List any other technical concepts or areas that relate to the question. This may include QoS, latency, signal processing, device compatibility, handover protocols, etc.

# 5. **Add Broader Categories**: Consider broader categories or interdisciplinary topics, such as user experience, data management, sustainability, and compliance with industry standards.

# 6. **Chain of Thought for Categorization**:
#    - Carefully analyze each question based on the steps above.
#    - Reflect on possible multiple relevant categories and assign them.

# ### Example Question Analysis

# **Question**: "{Which KPIs can be used to evaluate the performance of VoNR Accessibility?}"

# 1. **Question Type**: 
# 2. **Key terms **: "KPI metrics," "VoNR metrics," "network performance."
# 3. **Relation** : "performance evaluation"
# ---
# ### Input :
# Question:
# 1. What are the special considerations for defining the VoNR Retainability?

# ### Instructions for Categorizing All Questions:
# 1. Follow the analysis steps for each question, assigning **multiple categories** for more precise retrieval.
# 2. Once categorized, compile each question with its assigned categories into a structured format, such as:

# Give only the final answer as response and not the intermediate steps.
# """



# template_routing = """You are an advanced question analysis assistant specialized in enhancing query relevance. Your task is to analyze each question and extract **Key Terms** and **Relation** to help augment search queries. This will improve retrieval accuracy by identifying the most relevant chunks.

# **Instructions**:

# 1. **Key Terms**: Identify technical terms, metrics, specific jargon, or domain-specific language directly relevant to the question. These terms should cover:
#    - Specific metrics (e.g., KPIs, performance indicators)
#    - Extract Technical Keywords.
#    - Important technologies or procedures (e.g., network optimization, signal processing)
#    - Use all relevant terms that may appear in a database.
#    - add keywords with full name  If query contains any abbreviations or acronyms. use chain of thought.


# 2. **Relation**: Identify the main relationship or context expressed in the question. This should capture:
#    - The purpose or goal of the question (e.g., "performance evaluation," "troubleshooting," "parameter optimization")
#    - The underlying intent or process implied (e.g., "monitoring," "enhancing quality," "measuring efficiency")

# 3. **Output Format**:
#    - For each question, extract **Key Terms** and **Relation** and output in this format:

# ### Input:
# query: 1.What are the special considerations for defining the VoNR Retainability?
# 2. Which S-KPIs can be used to evaluate the performance of VoNR Accessibility?

# Give only the final answer as response and not the intermediate steps.
# """

template_routing = """You are an advanced question analysis assistant specialized in enhancing query relevance. Your task is to analyze each question and extract **Key Terms** and **Relation** to help augment search queries. This will improve retrieval accuracy by identifying the most relevant chunks.

**Instructions**:

1. **Key Terms**: Identify technical terms or domain-specific language directly relevant to the question. These terms should cover:
   - Extract technical keywords.
   - Important technologies or procedures 
   - Use all relevant terms that may appear in a database.
   - Add keywords with full names. If the query contains any abbreviations or acronyms, provide their full forms. Use chain of thought to understand the query's intention.
   - if question have S-KPIs then ("S-KPIs")
   

2. **Relation**: Identify the main relationship or context expressed in the question using keywords. This should capture:
   - The purpose or goal of the question (e.g., "performance evaluation," "troubleshooting," "parameter optimization") in keyword form.
   - The underlying intent or process implied (e.g., "monitoring," "enhancing quality," "measuring efficiency") in keyword form.

3. **Output Format**:
   - For each question, extract **Key Terms** and **Relation** and output in this format:

4. Add Full Form of KeyWords in Key Terms. Do not add short name for any abbreviations or acronyms
### Input:
query: 
1. What are the special considerations for defining the VoNR Retainability?

Give only the final answer as response and not any intermediate steps.
"""
# template_routing=template_routing.format(query=query)


cnsapiresponse = get_response_from_llama3(finalPrompt=template_routing, model='llama3:8b',temperature = 0.1,seed= 45)
print("cnsapiresponse : ", cnsapiresponse)


####################routing based on direct, indirect ######

# template = """You are an AI language model assistant tasked with categorizing telecom-related questions based on their intent. The user has provided several questions related to VoNR and network performance. Your goal is to classify each question into one or more of the following categories:

# 1. **Information**: Questions that seek factual data or knowledge.
# 2. **Troubleshooting**: Questions that address issues or problems and seek solutions.
# 3. **Comparative**: Questions that involve comparing different technologies, methods, or metrics.
# 4. **Recommendation**: Questions that seek advice or best practices.
# 5. **Clarification**: Questions that ask for further explanation or detail about a concept or term.
# 6. **Procedural**: Questions that inquire about specific processes or steps to achieve a task.

# ### Instructions:
# - Analyze each question carefully to determine its primary intent.
# - Assign one or more categories from the list above to each question based on its content.
# - Provide your classification in a clear format, indicating the question followed by its assigned category/categories.

# ### Input:
# 1. What happens when epsFbAtSessionSetup is set to INACTIVE, and what impact does it have on VoNR call establishment?
# 2. What is the impact of setting epsFbAtSessionSetup to INACTIVE on non-VoNR capable UE VoNR call establishment?
# 3. What is the recommended setting for epsFbAtSessionSetup, and why is it important for VoNR call establishment?
# 4. What are the special considerations for defining the VoNR Retainability?
# 5. What is the impact of replacing McfbCellProfile.epsFbAtSessionSetup with McfbCellProfileUeCfg.epsFbAtSessionSetup on VoNR call establishment?
# 6. What are the essential aspects to consider in planning for ESS performance simulations?
# 7. What are the two main reasons why inter-site anchoring is a powerful tool in extending 5G usage?

# ### Output Format:
# For each question, respond in the following format:
# - Question: [The original question]
# - Categories: [List of assigned categories, separated by commas]

# Give only the final answer as a response and not any intermediate steps.
# """
# cnsapiresponse = get_response_from_llama3(finalPrompt=template, model='llama3:8b')
# print(cnsapiresponse)