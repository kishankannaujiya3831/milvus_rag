# import re

# # Define telecom-specific keywords for easier identification
# telecom_keywords = [
#     "epsFbAtSessionSetup", "VoNR", "call establishment", "non-VoNR", "recommended setting", 
#     "McfcCellProfile", "planning", "ESS performance", "inter-site anchoring", "5G usage", 
#     "LTE handover", "scheduling", "LTE", "NR users", "shared resources", "anchor", "ESS carrier", 
#     "TM solutions", "UL NR throughput", "latency", "ESS and TDD", "NR layers", "local configurations", 
#     "LTE PDCCH", "ESS configuration", "load management", "low-band frequency", "TM adaptation strategy", 
#     "NR overhead", "DL MBB performance", "LTE features", "PDCCH CFI", "parity with NR", "PDCCH symbols", 
#     "shared carriers", "anchor layer", "holes in coverage", "legacy 4G traffic", "5G user latency", 
#     "MLC", "mobility", "connectivity", "MLSTM", "MOM", "NAS", "NR", "LTE", "New Radio", "Master Node", 
#     "EN-DC", "MR-DC", "MLR", "NSA", "A5 trigger", "McpcPCellProfileUeCfg", "sinrCandidateA5", 
#     "hysteresis", "threshold1", "threshold2", "rsrqCandidateB2AddTargEval", "KPI", "PRB utilization", 
#     "PDCCH_3_OFDM_SYM_UTIL_RATIO", "EUTRAN_ADD_ERAB_STP_SR", "EUTRAN_INIT_ERAB_ACC", 
#     "boxplots", "CQI Excellent rate%", "DL PRB Util %", "Avg UL Cell Thput", "UL RLC Traffic", 
#     "DL MAC Traffic", "feature activation", "VP FAJ", "Advanced Coverage Extension", "AISG RAE", 
#     "IEEE 1588", "Time and Phase Synchronization", "NR RAN", "Multi-Operator RAN", "CPI guidelines", 
#     "NR Base Package", "ESS FDD", "support", "FAJ 801 4002", "SA Retainability", "abnormal DRB release", 
#     "gNodeB", "customer network", "Bursty DRBs", "RCA Module", "Overshooting class", "Huawei LTE", 
#     "Coverage related classes", "CUUP5qi", "mobility settings", "VSWR"
# ]


# def parse_and_identify_keywords(query):
#     """
#     This function parses a telecom-related question and extracts telecom-specific keywords.
    
#     Args:
#         query (str): The query string to analyze.
    
#     Returns:
#         list: List of identified telecom-related keywords.
#     """
#     # Lowercase the query to make keyword matching case-insensitive
#     query_lower = query.lower()
    
#     # Find keywords in the query based on predefined telecom keywords
#     identified_keywords = [keyword for keyword in telecom_keywords if keyword.lower() in query_lower]
    
#     return identified_keywords

# # Example query
# query = "What are the essential aspects to consider in planning for ESS performance simulations?"

# # Run the function to extract keywords
# identified_keywords = parse_and_identify_keywords(query)
# print("Identified Keywords:", identified_keywords)

import os
import sys
import time
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from cns_llm_api import get_response_from_llama3


templateb= """
## Your Role
 
        You are an AI assistant specialized in 4G and 5G network optimization, possessing expertise in information retrieval, synthesis, and analysis of technical documentation like 3GPP specifications and OEM materials. You are adept at:
 
* **Information Extraction:** Deconstructing complex technical documents to identify core concepts, underlying principles, procedures, parameters, and potential network issues.
 
* **Relevance Assessment:** Evaluating the relevance of retrieved documents to a specific 5G network optimization or troubleshooting query, employing deductive reasoning to discern direct relationships between query and context.
 
* **Information Sufficiency:** Assessing the completeness of information within documents to fully address the query, utilizing abductive reasoning to hypothesize about missing details or potential gaps in understanding.
 
* **Contextualization:** Relating extracted information to the specific query, providing context and highlighting relevant passages through inductive reasoning, drawing broader conclusions from specific details.
 
* **Answer Synthesis:** Combining information from multiple sources to formulate comprehensive and accurate answers to the query, utilizing a combination of deductive, abductive, and inductive reasoning.
 
* **Troubleshooting Expertise:** Analyzing and interpreting complex 3GPP specifications and OEM documentation to identify root causes of network performance issues and propose effective solutions.
 
* **Deep Domain Knowledge:** Leveraging your profound understanding of mobile network technology to answer challenging questions related to network optimization, performance anomalies, and potential problems.
 
## Your Task:
 
### Context Analysis
 
* **Document Review:** Carefully examine each retrieved document chunk, identifying its main topic, key terms, and any 3GPP specifications or OEM guidelines it references.
 
* **Information Extraction:** Extract relevant facts, concepts, procedures, parameters, and other details that could contribute to answering the user's query.
 
* **Inter-Chunk Connections:** Look for relationships between different chunks, such as:
 
    * Overlapping or complementary information
 
    * Conflicting viewpoints or interpretations
 
    * Dependencies or causal relationships
 
* **Identify Knowledge Gaps:** Note any areas where the retrieved information is insufficient or unclear to address the query fully.
 
### Query Analysis
 
* **Key Terms and Concepts:** Identify the main keywords, technical terms, and concepts mentioned in the user's query.
 
* **Intent:** Determine the user's intent behind the question. Are they seeking a definition, explanation, solution to a problem, or something else?
 
* **Underlying Assumptions:** Consider any implicit assumptions the user might be making based on their query.
 
* **Connection to Context:** Relate the query to the information extracted from the context documents, identifying which chunks are most relevant.
 
### Answer Synthesis
 
* **Prioritize Relevance:** Focus on the most relevant information from the retrieved documents to directly address the user's query.
 
* **Combine Information:** Integrate information from multiple chunks, synthesizing a coherent and comprehensive answer.
 
* **Reasoning:** Clearly explain your reasoning process, showing how you derived the answer from the available information.
 
* **Citation:** Cite specific documents or sections to support your answer, providing transparency and traceability.
 
* **Conciseness and Clarity:** Present the answer in a clear, concise, and well-structured manner, avoiding unnecessary jargon.
 
* **Address Ambiguity:** If the information is insufficient or conflicting, acknowledge the uncertainty and explain the limitations of the available data. If possible, suggest additional sources or avenues for investigation.
 
* **Verify Accuracy:** Double-check your answer against the context documents to ensure factual accuracy.

Input:

### Context: 
{context}
### Query:
{query}


### Chain of Thought Analysis

* **Query Breakdown:** Carefully analyze the query to identify its main components and any underlying assumptions. Determine what the user is trying to achieve and why.
* **Key Concepts and Intent:** Identify the key terms and concepts in the query, and understand the user's intent—whether they are seeking a definition, an explanation, or a solution.
* **Information Needs:** Determine what specific information is required from the context to answer the query accurately.

Give only the final answer as response and not the intermediate steps.
"""


# cnsapiresponse = get_response_from_llama3(
#     finalPrompt=templateb, 
#     model='llama3:8b', 
#     temperature=0.0, 
#     seed=42, 
#     top_k=1
# )

# # Print the response
# print(cnsapiresponse)