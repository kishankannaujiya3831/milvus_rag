from cns_llm_api import get_response_from_llama3
from langchain_core.prompts import PromptTemplate
import re

def safe_search(pattern, text):
    match = re.search(pattern, text)
    return match.group(1) if match else None

# def prompt_fun1(prompt):
question = "What happens when epsFbAtSessionSetup is set to INACTIVE, and what impact does it have on VoNR call establishment?"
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
cnsapiresponse = get_response_from_llama3(finalPrompt=template_queryintent, model='llama3.2:3b')
print("third cnsresponse  are : ",cnsapiresponse)



#     response_dict = {
#         "Intention": safe_search(r"\*\*Intention\*\*:\s*(.+)", cnsapiresponse),
#         "Classification": safe_search(r"\*\*Classification\*\*:\s*(.+)", cnsapiresponse),
#         "Complexity": safe_search(r"\*\*Complexity\*\*:\s*(.+)", cnsapiresponse),
#         "Key Components": safe_search(r"\*\*Key Components\*\*:\s*(.+)", cnsapiresponse),
#     }
#     return response_dict


# import pandas as pd

# question_file = r"/home/EKRAUMJ/milvus_rag/data/qna_version5.csv"
# df = pd.read_csv(question_file, encoding='ISO-8859-1')

# new_data = {
#     "sl_no": [],
#     "question": [],
#     "context": [],
#     "ground_truth": [],
#     "classification": [],
#     "Intention": [],
#     "Classification": [],
#     "Complexity": [],
#     "Key Components": []
# }
# count=0
# for idx, row in df.iterrows():
#     response = prompt_fun1(row['question'])
#     new_data["sl_no"].append(row['sl_no'])
#     new_data["question"].append(row['question'])
#     new_data["context"].append(row['context'])
#     new_data["ground_truth"].append(row['ground_truth'])
#     new_data["classification"].append(row['classification'])
#     new_data["Intention"].append(response.get("Intention"))
#     new_data["Classification"].append(response.get("Classification"))
#     new_data["Complexity"].append(response.get("Complexity"))
#     new_data["Key Components"].append(response.get("Key Components"))
#     break
# # Create a new DataFrame for the output
# output_df = pd.DataFrame(new_data)

# # Save to a new CSV file
# # output_file = r"/home/EKRAUMJ/milvus_rag/data/qna_version5_with_intention.csv"
# # output_df.to_csv(output_file, index=False, encoding='ISO-8859-1')

# # print("New CSV file created with additional columns:", output_file)


