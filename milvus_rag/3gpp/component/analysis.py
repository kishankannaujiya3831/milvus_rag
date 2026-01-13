import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from cns_llm_api import get_response_from_llama3
import re

# question = "What is the settable value for A5 trigger when configuring in McpcPSCellProfileUeCfg, considering sinrCandidateA5 and hysteresis?"

question = "Describe the functional split in NG-RAN architecture."
# templatefinalprompt = f"""
# ### **Guidelines for Answering**
# 1. **Analyze the Question:** Break down the question into:
#     - The main focus (what the question is primarily about).
#     - Subcomponents or subquestions (if the question can be divided into smaller parts).
# 2. **Understand the Chunks:** Carefully review the provided chunks to identify only the parts that directly answer the question or its subcomponents.
# 3. **Filter Out Unnecessary Information:** Exclude any details from the chunks that are not directly relevant to the question.
# 4. **Structure the Answer:** Organize the key points into a clear and concise format, ensuring all subcomponents or subquestions are addressed thoroughly.
# 5. **Answer Only the Question:** Do not include intermediate steps, unrelated details, or assumptions. Keep the answer precise and directly relevant.

# ---

# ### **Question:**
# {question}

# ### **Chunks (Context):**

# ---

# ### **Instruction:**
# Using the guidelines above:
# 1. Provide a clear, structured answer to the question based solely on the provided chunks.
# 2. Ensure your answer addresses all subcomponents or subquestions derived from the main question.
# 3. Do not include unnecessary or speculative details. The answer must be accurate and complete, directly tied to the given chunks.

# ---

# ### **Your Answer:**
# """

# templatefinalprompt = f"""
# ### **Guidelines for Answering**
# 1. **Address the Core Question**:
#    - Directly answer the query with precision and clarity.
#    - Use logical arguments backed by relevant chunks.
# 2. **Be Concise and Well-Structured**:
#    - Begin with a summary sentence.
#    - Follow up with bulleted or numbered points for clarity.
# 3. **Avoid Irrelevant Details**:
#    - Focus solely on the context provided in the chunks.
#    - Avoid speculative or extraneous content.

# ---

# ### **Question:**
# {question}

# ### **Chunks (Context):**
# ['The Change history_Date is None, indicating that there is currently no record of any changes made to this document. The Change history_Meeting refers to RP-83, suggesting a specific meeting where updates were discussed and possibly implemented. Meanwhile, the Change history_TDoc is listed as RP-190540, which could be a reference number or identifier for this document within the company\'s records system. Furthermore, the Change history_CR states "0143", signifying that this change request falls under the category of adjustments with this specific identification number attached to it. Interestingly, the Change history_Rev shows "-" (minus), indicating perhaps that there has been no revision applied up until now or that this particular piece of information is not applicable at present time frame. Moving on to Change history_Cat where we find it categorized under "F", possibly signifying it belongs to a specific category or type within the company\'s framework for document management and classification purposes. Looking into Change history_Subject/Comment, we find out that Misalignments with other Specifications were noted as part of these changes made so far in history records maintained by virtue of this particular entry point provided here - clearly indicating areas where discrepancies exist relative others known specs available at hand currently anyway regardless whatever may be done afterward going forward indeed. Lastly, Change history_New Version informs us about the latest version number implemented following these series steps undertaken throughout previous time frames covered henceforth till today indeed going forward ahead always looking out further developments taking place regularly without any hindrances whatsoever hopefully indeed all will go smoothly with continuous updates coming our way periodically maintaining perfect harmony amongst everything we do.  The Change history_Date is None, indicating that there is currently no change record available. The meeting associated with this change is RP-83. The TDoc number linked to this change is RP-190543, and the CR number is 0146. This change has been revised twice, denoted by a revision number of 2, and categorized as F. The subject or comment for this change is related to RLF triggering when RLC reaches maximum retransmission, and the new version of this change is 15.5.0.', 'The Change history_Date is None, indicating that there is no specific date associated with this change. The Change history_Meeting was RP-102, which refers to a particular meeting where discussions took place regarding this change. Additionally, the Change history_TDoc is RP-233885, providing further context about the technical documentation related to this change. Furthermore, the Change history_CR is 0738, signifying a specific change request identifier. Also, the Change history_Rev is 1, indicating that this is the first revision of this change. Moreover, the Change history_Cat is A, suggesting a categorization or priority level for this change. The Change history_Subject/Comment mentions Correction on NR SL Stage 2, offering insight into the subject matter and comment made regarding this change. Finally, the Change history_New Version is 17.7.0, representing the new version number associated with this change.  The Change history_Date is None, indicating that there is currently no change record available. The meeting associated with this change is RP-102. The TDoc number assigned to this change is RP-233888, and the CR number is 0744. This change has been revised once, denoted as Rev 1, and it belongs to category F. The subject or comment for this change is Correction on the SidelinkUEInformationNR message. Finally, the New Version of this change is 17.7.0.  The Change history_Date is None, indicating that there is no specific date recorded for this change. The Change history_Meeting was RP-102, which refers to a particular meeting where changes were discussed and decided upon. The TDoc associated with this change is RP-233889, representing the technical documentation related to the modification. The CR number linked to this change is 0747, serving as a reference point for further tracking or review. The Change history_Rev is "-", denoting that there have been no revisions made to this particular change record. Additionally, it has been categorized under Change history_Cat, with the value "F", suggesting it falls under a specific classification category. Furthermore, the subject matter and comment provided are Correction of Paging with PEI, giving insight into what prompted the need for this change. Lastly, the new version following this update is designated as 17.7.0 in Change history_New Version.', 'The change history date is None, indicating that there has been no update to this record yet. The meeting identifier associated with this change history is RP-95, which represents a specific meeting or conference where discussions took place regarding this particular change. The technical document number related to the change history is RP-220837, providing additional context and information about the technical aspects of the change itself. In terms of version control, the change request (CR) associated with this change has been assigned the identifier 0407, demonstrating that this specific change was formally documented and tracked as part of an organized process for managing updates or modifications to existing systems or documents. Furthermore, the revision number related to this change is 1, signifying that this represents a single version or update within a broader series of revisions. From a categorization perspective, the category assigned to this change history is B, indicating its classification within a specific framework or taxonomy for changes. The subject or comment field of the change history provides further insight into the nature and scope of the change itself, describing it as the introduction of RACH triggers for T_ADV in NR E-CID [NRTADV], which gives an idea about what this update involves. Lastly, the new version identifier associated with this change is 17.0.0, suggesting that this represents a significant update or revision within a broader development or evolution process.  The change history dates back to None, and it was discussed in a meeting labeled RP-95. The technical document associated with this revision is RP-220475, and the Change Request number is 0408. This revision has been made one time, and its category is B. The subject or comment for this change is the introduction of NR operation up to 71GHz, and the new version number as a result of this change is 17.0.0.  The change history for this item is as follows: Change history_Date was None, and the meeting was RP-95. The technical document related to this change is TDoc RP-220499, and the configuration request number is CR 0411. This change has been revised one time, and its category is B. The subject of this change, or a comment regarding it, is Stage 2 CR for UL Tx switching enhancement. As a result of this change, the new version available is 17.0.0.']

# ---

# ### **Example of the Desired Answer Style:**
# Based on the provided chunks, the significance of [topic] can be summarized as follows:
# * [Key point 1]
# * [Key point 2]
# * [Key point 3]
# In essence, [brief summary sentence tying it together].

# ---

# ### **Instruction:**
# Using the guidelines and example above:
# 1. Provide a concise, structured answer based on the context.
# 2. Ensure the answer directly addresses the question, with no unnecessary details.
# 3. Follow the logical flow and style of the example answer.

# ---

# ### **Your Answer:**
# """




# cnsapiresponse = get_response_from_llama3(finalPrompt=templatefinalprompt, model='llama3.2:3b',temperature = 0.3)
# print(cnsapiresponse)



# import pandas as pd
# question_file = r"/home/EKRAUMJ/milvus_rag/data/3gpp_eval_questions.xlsx"
# data = pd.read_excel(question_file)
# data.columns = data.columns.str.strip()
# count=0
# results = []
# for index, row in data.iterrows():
#     prompt = row['question']
#     print("count ",prompt)



import pandas as pd
import requests
# df=pd.read_csv("/home/EKRAUMJ/milvus_rag/3gpp/component/routing.csv")


# for item in df.iterrows():
#     q1=item['Question']
#     payload1 = {
#             "sentences": q1
#         }
#     response = requests.post(url="http://10.174.134.137:8510/bgelarge", json=payload1)

#     embeddings = response.json()
#     query_embedding = embeddings[0]
    
    
#     milvus_routing_answer = item['milvus_routing_answer']
#     payload1 = {
#             "sentences": milvus_routing_answer
#         }
#     response = requests.post(url="http://10.174.134.137:8510/bgelarge", json=payload1)

#     embeddings = response.json()
#     milvus_routing_answer_embedding = embeddings[0]

    
    
#     vespa_routing_answer = item['vespa_routing_answer']
#     payload1 = {
#             "sentences": vespa_routing_answer
#         }
#     response = requests.post(url="http://10.174.134.137:8510/bgelarge", json=payload1)

#     embeddings = response.json()
#     vespa_routing_answer_embedding = embeddings[0]




import pandas as pd
import numpy as np
import requests

# Read the CSV file
csv_file = "/home/EKRAUMJ/milvus_rag/3gpp/component/SyntheticQnA.xlsx"  # Update with the actual file path
df = pd.read_excel(csv_file)

# Initialize lists to store cosine similarity results
milvus_cosine_similarities = []
vespa_cosine_similarities = []

# Define a function to calculate cosine similarity
def cosine_similarity(vec1, vec2):
    vec1 = np.array(vec1)
    vec2 = np.array(vec2)
    return np.dot(vec1, vec2) / (np.linalg.norm(vec1) * np.linalg.norm(vec2))

# Iterate over each row in the DataFrame
for _, item in df.iterrows():
    # Get the question and calculate its embedding
    q1 = item['LLM Answer(Ground Truth)']
    print("q1 ",q1)
    payload = {"sentences": [q1]}
    response = requests.post(url="http://10.174.134.137:8510/bgelarge", json=payload)
    
    query_embedding = response.json()[0]

    # Calculate embedding for milvus_routing_answer
    milvus_routing_answer = item['ChatGPT']
    payload = {"sentences": [milvus_routing_answer]}
    response = requests.post(url="http://10.174.134.137:8510/bgelarge", json=payload)
    milvus_routing_answer_embedding = response.json()[0]

    # Calculate embedding for vespa_routing_answer
    vespa_routing_answer = item['NotebookLM']
    payload = {"sentences": [vespa_routing_answer]}
    response = requests.post(url="http://10.174.134.137:8510/bgelarge", json=payload)
    vespa_routing_answer_embedding = response.json()[0]

    # Compute cosine similarities
    milvus_similarity = cosine_similarity(query_embedding, milvus_routing_answer_embedding)
    vespa_similarity = cosine_similarity(query_embedding, vespa_routing_answer_embedding)
    
    
    # Append results to the lists
    milvus_cosine_similarities.append(milvus_similarity)
    vespa_cosine_similarities.append(vespa_similarity)


# Add the cosine similarity results as new columns to the DataFrame
df['ChatGPT'] = milvus_cosine_similarities
df['NotebookLM'] = vespa_cosine_similarities

# Save the updated DataFrame to a new CSV file
df.to_csv('updated_questions_with_similarities.csv', index=False)

print("Cosine similarities calculated and saved to CSV.")
