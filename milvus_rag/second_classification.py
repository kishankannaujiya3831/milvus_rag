from cns_llm_api import get_response_from_llama3
from langchain_core.prompts import PromptTemplate
import re

def safe_search(pattern, text):
    match = re.search(pattern, text)
    return match.group(1) if match else None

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
    cnsapiresponse = get_response_from_llama3(finalPrompt=template_queryintent, model='llama3.2:3b',temperature = 0.3)
    # print("second cnsresponse  are : ",cnsapiresponse)
    # return cnsapiresponse

    response_dict = {
        "Intention": safe_search(r"Intention:\s*(.*)", cnsapiresponse),
        "Classification": safe_search(r"Classification:\s*(.*)", cnsapiresponse),
        "Complexity": safe_search(r"Complexity:\s*(.*)", cnsapiresponse),
        "Key Components": safe_search(r"Key Components:\s*(.*)", cnsapiresponse),
    }

    return response_dict


def prompt_fun1(prompt):
    question = prompt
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
    
    # Call the LLM API
    cnsapiresponse = get_response_from_llama3(finalPrompt=templatefinalprompt, model='llama3:8b')
    print("first classification cnsapiresponse ", cnsapiresponse)
    return cnsapiresponse


def prompt_fun3(prompt):
    question = prompt
    template_querymod = """
    **Role**
    You are an AI Assistant specializing in language interpretation and domain-specific knowledge for telecom-related queries.

    **Task**: 
    Analyze a user query to determine the best method for query modification (expansion, rewriting, decomposition) within a Retrieval-Augmented Generation (RAG) system.

    **User Query**: {question}

    ### Instructions:

    1. **Extract Key Components**: Identify relevant telecom-specific terms, technologies, services, and key phrases (e.g., 5G, network latency, spectrum allocation, throughput).
    - Look for technical jargon, metrics, or any notable domain-specific language that may affect how the query is interpreted.

    2. **Evaluate Query Structure**:
    - Assess the **length**, **complexity**, and **clarity** of the query. 
    - Identify potential ambiguities (e.g., multiple clauses, unclear references) or cases where additional information might be needed.

    3. **Determine Modification Type**:
    - **Query Expansion**: Suggest this if the query is too narrow and would benefit from related terms (e.g., adding 4G to a query about 5G performance).
    - **Query Rewriting**: Recommend this if the query lacks clarity or is too broad, and needs to be focused or rephrased for precision (e.g., a vague question about network speed).
    - **Query Decomposition**: Indicate this if multiple sub-questions or aspects are present that should be handled separately (e.g., performance issues and device compatibility in the same query).

    ### Additional Guidance:
    - **For Query Expansion**: Focus on adding relevant telecom terms or related technologies that broaden the scope of the query while retaining its core purpose.
    - **For Query Rewriting**: Aim to simplify or rephrase the query to improve clarity, ensuring it's direct and actionable.
    - **For Query Decomposition**: Identify if multiple questions or layers of inquiry are present, and suggest how to break them into manageable sub-queries for better accuracy in retrieval.

    ### Example Scenarios for Query Modifications:
    - **Expansion**: "How does 5G perform in urban areas?" → Consider expanding to "How does 5G perform in urban and rural areas, compared to 4G?"
    - **Rewriting**: "Why is my speed slow?" → Rephrase to "What factors could be causing slow 5G speeds during off-peak hours?"
    - **Decomposition**: "What is the latency of 5G, and how does it compare to 4G during heavy traffic?" → Break into two questions: "What is the latency of 5G?" and "How does 5G latency compare to 4G during heavy traffic?"

    ### Output Format:
    - **Key Components**: [List the extracted telecom-related terms and key phrases]
    - **Structure Assessment**: [Brief statement on length, complexity, and ambiguity]
    - **Modification Recommendation**: [Expansion, Rewriting, or Decomposition]

    Generate the final answer and not the intermediate steps.

    """
    template_queryintent = template_querymod.format(question=question)
    # Call the LLM API
    cnsapiresponse = get_response_from_llama3(finalPrompt=template_queryintent, model='llama3:8b')
    print("third cnsresponse  are : ",cnsapiresponse)
    return cnsapiresponse


# import pandas as pd

# question_file = r"/home/EKRAUMJ/milvus_rag/data/qna_version5.csv"
# df = pd.read_csv(question_file, encoding='ISO-8859-1')

# new_data = {
#     "sl_no": [],
#     "question": [],
#     "context": [],
#     "ground_truth": [],
#     "classification": [],
#     "Classification": [],
#     "queryintent": [],
#     "querymodification": []
# }
# count=0
# for idx, row in df.iterrows():
#     response1 = prompt_fun1(row['question'])
#     response2 = prompt_fun2(row['question'])
#     response3 = prompt_fun3(row['question'])

#     new_data["sl_no"].append(row['sl_no'])
#     new_data["question"].append(row['question'])
#     new_data["context"].append(row['context'])
#     new_data["ground_truth"].append(row['ground_truth'])
#     new_data["classification"].append(row['classification'])
#     # new_data["Intention"].append(response.get("Intention"))
#     # new_data["Classification"].append(response.get("Classification"))
#     # new_data["Complexity"].append(response.get("Complexity"))
#     # new_data["Key Components"].append(response.get("Key Components"))

#     new_data["Classification"].append(response1)
#     new_data["queryintent"].append(response2)
#     new_data["querymodification"].append(response3)
    
# # Create a new DataFrame for the output
# output_df = pd.DataFrame(new_data)

# # Save to a new CSV file
# output_file = r"/home/EKRAUMJ/milvus_rag/data/qna_version5_with_all.csv"
# output_df.to_csv(output_file, index=False)

# print("New CSV file created with additional columns:", output_file)
q1 = "What is the impact of setting epsFbAtSessionSetup to INACTIVE on non-VoNR capable UE VoNR call establishment?"
print(prompt_fun2(q1))