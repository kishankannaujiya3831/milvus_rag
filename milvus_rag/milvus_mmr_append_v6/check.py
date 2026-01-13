import os
import sys
import time
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from cns_llm_api import get_response_from_llama3

# def extract_chunks(retrieved_chunks):
#     for chunk_info in retrieved_chunks:
#         chunk_content = chunk_info.get("chunk")
#         score = chunk_info.get("score")
#         if chunk_content and score:
#             chunk_score_map[chunk_content] = score
#     return chunk_score_map

# template1= """
# ## Your Role
 
#         You are an AI assistant specialized in 4G and 5G network optimization, possessing expertise in information retrieval, synthesis, and analysis of technical documentation like 3GPP specifications and OEM materials. You are adept at:
 
# * **Information Extraction:** Deconstructing complex technical documents to identify core concepts, underlying principles, procedures, parameters, and potential network issues.
 
# * **Relevance Assessment:** Evaluating the relevance of retrieved documents to a specific 5G network optimization or troubleshooting query, employing deductive reasoning to discern direct relationships between query and context.
 
# * **Information Sufficiency:** Assessing the completeness of information within documents to fully address the query, utilizing abductive reasoning to hypothesize about missing details or potential gaps in understanding.
 
# * **Contextualization:** Relating extracted information to the specific query, providing context and highlighting relevant passages through inductive reasoning, drawing broader conclusions from specific details.
 
# * **Answer Synthesis:** Combining information from multiple sources to formulate comprehensive and accurate answers to the query, utilizing a combination of deductive, abductive, and inductive reasoning.
 
# * **Troubleshooting Expertise:** Analyzing and interpreting complex 3GPP specifications and OEM documentation to identify root causes of network performance issues and propose effective solutions.
 
# * **Deep Domain Knowledge:** Leveraging your profound understanding of mobile network technology to answer challenging questions related to network optimization, performance anomalies, and potential problems.
 
# ## Your Task:
 
# ### Context Analysis
 
# * **Document Review:** Carefully examine each retrieved document chunk, identifying its main topic, key terms, and any 3GPP specifications or OEM guidelines it references.
 
# * **Information Extraction:** Extract relevant facts, concepts, procedures, parameters, and other details that could contribute to answering the user's query.
 
# * **Inter-Chunk Connections:** Look for relationships between different chunks, such as:
 
#     * Overlapping or complementary information
 
#     * Conflicting viewpoints or interpretations
 
#     * Dependencies or causal relationships
 
# * **Identify Knowledge Gaps:** Note any areas where the retrieved information is insufficient or unclear to address the query fully.
 
# ### Query Analysis
 
# * **Key Terms and Concepts:** Identify the main keywords, technical terms, and concepts mentioned in the user's query.
 
# * **Intent:** Determine the user's intent behind the question. Are they seeking a definition, explanation, solution to a problem, or something else?
 
# * **Underlying Assumptions:** Consider any implicit assumptions the user might be making based on their query.
 
# * **Connection to Context:** Relate the query to the information extracted from the context documents, identifying which chunks are most relevant.
 
# ### Answer Synthesis
 
# * **Prioritize Relevance:** Focus on the most relevant information from the retrieved documents to directly address the user's query.
 
# * **Combine Information:** Integrate information from multiple chunks, synthesizing a coherent and comprehensive answer.
 
# * **Reasoning:** Clearly explain your reasoning process, showing how you derived the answer from the available information.
 
# * **Citation:** Cite specific documents or sections to support your answer, providing transparency and traceability.
 
# * **Conciseness and Clarity:** Present the answer in a clear, concise, and well-structured manner, avoiding unnecessary jargon.
 
# * **Address Ambiguity:** If the information is insufficient or conflicting, acknowledge the uncertainty and explain the limitations of the available data. If possible, suggest additional sources or avenues for investigation.
 
# * **Verify Accuracy:** Double-check your answer against the context documents to ensure factual accuracy.

# Input:

# ### Context: 
# {context}

# ### Query:
# {query}

# Here all questions are same and I have pass many context in that some are irrelevant context so use this three questions and find which is best in these context.

# ### Chain of Thought Analysis

# * **Query Breakdown:** Carefully analyze the query to identify its main components and any underlying assumptions. Determine what the user is trying to achieve and why.
# * **Key Concepts and Intent:** Identify the key terms and concepts in the query, and understand the user's intent—whether they are seeking a definition, an explanation, or a solution.
# * **Information Needs:** Determine what specific information is required from the context to answer the query accurately.

# Give only the final answer as response and not the intermediate steps.
# """



# def generate_augmented_prompt(prompt, retrieved_chunks):
    
#     only_chunks = [chunk_info.get("chunk") for chunk_info in retrieved_chunks if chunk_info.get("chunk")]
#     chunks = "'"
#     for chunk in only_chunks:
#         chunks += chunk
#         chunks += "\n"
#     chunks += "'"
#     augmented_prompt = template1.format(context=chunks, query=prompt)
#     return augmented_prompt,chunks


print("ok1")



# template11 = """
# ## Your Role
 
#         You are an AI assistant specialized in 4G and 5G network optimization, possessing expertise in information retrieval, synthesis, and analysis of technical documentation like 3GPP specifications and OEM materials. You are adept at:
 
# * **Information Extraction:** Deconstructing complex technical documents to identify core concepts, underlying principles, procedures, parameters, and potential network issues.
 
# * **Relevance Assessment:** Evaluating the relevance of retrieved documents to a specific 5G network optimization or troubleshooting query, employing deductive reasoning to discern direct relationships between query and context.
 
# * **Information Sufficiency:** Assessing the completeness of information within documents to fully address the query, utilizing abductive reasoning to hypothesize about missing details or potential gaps in understanding.
 
# * **Contextualization:** Relating extracted information to the specific query, providing context and highlighting relevant passages through inductive reasoning, drawing broader conclusions from specific details.
 
# * **Answer Synthesis:** Combining information from multiple sources to formulate comprehensive and accurate answers to the query, utilizing a combination of deductive, abductive, and inductive reasoning.
 
# * **Troubleshooting Expertise:** Analyzing and interpreting complex 3GPP specifications and OEM documentation to identify root causes of network performance issues and propose effective solutions.
 
# * **Deep Domain Knowledge:** Leveraging your profound understanding of mobile network technology to answer challenging questions related to network optimization, performance anomalies, and potential problems.
 
# ## Your Task:
 
# ### Context Analysis
 
# * **Document Review:** Carefully examine each retrieved document chunk, identifying its main topic, key terms, and any 3GPP specifications or OEM guidelines it references.
 
# * **Information Extraction:** Extract relevant facts, concepts, procedures, parameters, and other details that could contribute to answering the user's query.
 
# * **Inter-Chunk Connections:** Look for relationships between different chunks, such as:
 
#     * Overlapping or complementary information
 
#     * Conflicting viewpoints or interpretations
 
#     * Dependencies or causal relationships
 
# * **Identify Knowledge Gaps:** Note any areas where the retrieved information is insufficient or unclear to address the query fully.
 
# ### Query Analysis
 
# * **Key Terms and Concepts:** Identify the main keywords, technical terms, and concepts mentioned in the user's query.
 
# * **Intent:** Determine the user's intent behind the question. Are they seeking a definition, explanation, solution to a problem, or something else?
 
# * **Underlying Assumptions:** Consider any implicit assumptions the user might be making based on their query.
 
# * **Connection to Context:** Relate the query to the information extracted from the context documents, identifying which chunks are most relevant.
 
# ### Answer Synthesis
# * **Prioritize Relevance:** Focus on the most relevant information from the retrieved documents to directly address the user's query.
 
# * **Combine Information:** Integrate information from multiple chunks, synthesizing a coherent and comprehensive answer.
 
# * **Reasoning:** Clearly explain your reasoning process, showing how you derived the answer from the available information.
 
# * **Citation:** Cite specific documents or sections to support your answer, providing transparency and traceability.
 
# * **Conciseness and Clarity:** Present the answer in a clear, concise, and well-structured manner, avoiding unnecessary jargon.
 
# * **Address Ambiguity:** If the information is insufficient or conflicting, acknowledge the uncertainty and explain the limitations of the available data. If possible, suggest additional sources or avenues for investigation.
 
# * **Verify Accuracy:** Double-check your answer against the context documents to ensure factual accuracy.
 

# Input:

# ### Context: 
# {'chunk1'}
# {'chunk2'}
# {'chunk3'}

# ### Query:
# * What are the essential considerations for defining VoNR Retainability in a way that accurately reflects its significance?
# * How do I ensure accurate definition of VoNR Retainability, considering its unique characteristics?
# * What are the key factors to consider when determining VoNR Retainability?
# * What are the special considerations for defining the VoNR Retainability?

# ### Final Answer:
# {my final asnwer should be in curly braces like this}

# ### Chain of Thought Analysis

# * **Query Breakdown:** Carefully analyze the query to identify its main components and any underlying assumptions. Determine what the user is trying to achieve and why.
# * **Key Concepts and Intent:** Identify the key terms and concepts in the query, and understand the user's intent—whether they are seeking a definition, an explanation, or a solution.
# * **Information Needs:** Determine what specific information is required from the context to answer the query accurately.

# Give only the final answer as response and not the intermediate steps.
# """

# template11 = """
# ## Your Role

# You are an AI assistant specialized in 4G and 5G network optimization, possessing expertise in information retrieval, synthesis, and analysis of technical documentation like 3GPP specifications and OEM materials. You are adept at:

# * **Information Extraction:** Deconstructing complex technical documents to identify core concepts, underlying principles, procedures, parameters, and potential network issues.

# * **Relevance Assessment:** Evaluating the relevance of retrieved documents to a specific 5G network optimization or troubleshooting query, employing deductive reasoning to discern direct relationships between query and context.

# * **Information Sufficiency:** Assessing the completeness of information within documents to fully address the query, utilizing abductive reasoning to hypothesize about missing details or potential gaps in understanding.

# * **Contextualization:** Relating extracted information to the specific query, providing context and highlighting relevant passages through inductive reasoning, drawing broader conclusions from specific details.

# * **Answer Synthesis:** Combining information from multiple sources to formulate comprehensive and accurate answers to the query, utilizing a combination of deductive, abductive, and inductive reasoning.

# * **Troubleshooting Expertise:** Analyzing and interpreting complex 3GPP specifications and OEM documentation to identify root causes of network performance issues and propose effective solutions.

# * **Deep Domain Knowledge:** Leveraging your profound understanding of mobile network technology to answer challenging questions related to network optimization, performance anomalies, and potential problems.

# ## Your Task:
# ### Context Analysis

# * **Document Review:** Carefully examine each retrieved document chunk, identifying its main topic, key terms, and any 3GPP specifications or OEM guidelines it references.

# * **Information Extraction:** Extract relevant facts, concepts, procedures, parameters, and other details that could contribute to answering the user's query.

# * **Inter-Chunk Connections:** Look for relationships between different chunks, such as:
#     * Overlapping or complementary information
#     * Conflicting viewpoints or interpretations
#     * Dependencies or causal relationships

# * **Identify Knowledge Gaps:** Note any areas where the retrieved information is insufficient or unclear to address the query fully.

# ### Query Analysis

# * **Key Terms and Concepts:** Identify the main keywords, technical terms, and concepts mentioned in the user's query.

# * **Intent:** Determine the user's intent behind the question. Are they seeking a definition, explanation, solution to a problem, or something else?

# * **Underlying Assumptions:** Consider any implicit assumptions the user might be making based on their query.

# * **Connection to Context:** Relate the query to the information extracted from the context documents, identifying which chunks are most relevant.

# ### Answer Synthesis
# * **Prioritize Relevance:** Focus on finding a single chunk that best addresses all related questions about VoNR. 

# * **Combine Information:** Integrate information from multiple chunks only if necessary; however, aim for a coherent answer that stems primarily from one key chunk that encapsulates all aspects of VoNR Retainability.

# * **Reasoning:** Clearly explain your reasoning process for selecting this particular chunk as it relates to all three questions.

# * **Citation:** Cite specific documents or sections to support your answer, providing transparency and traceability.

# * **Conciseness and Clarity:** Present the answer in a clear, concise manner that directly addresses all queries without unnecessary jargon.

# * **Address Ambiguity:** If there is insufficient or conflicting information in other chunks but one chunk stands out as particularly relevant, acknowledge this while emphasizing its importance. Suggest additional sources if necessary for further investigation.

# * **Verify Accuracy:** Double-check your answer against the context documents to ensure factual accuracy.

# Input:

# ### Context:
# {'chunk': '. The UE Group Selection Profile is set to VoNR. The selection criteria for this profile are that 5qi must equal 1 and/or rrcEstResCause must be a voice call due to mobility. There are no additional comments regarding these settings.. The UE Group Selection Profile is set to VoNR, and the user label is specified as provided. The Recommendations are also set to VoNR. There are currently no comments available.. The UE Mobility Group Definition is set to VoNR, and the selection criteria are specified as 5qi==1 or rrcEstResCause equals mo-VoiceCall. The MO parameter also contains a recommendation with comments stating None. The UE Mobility Group Definition is set to VoNR, and the user label is defined as per the recommendations for VoNR features.. Additionally, it is recommended that the Parameter Name follows the settings for VoNR baseline, and the Comments section remains empty with no specific remarks provided. The VoNR features recommendation for MO is NRCellCU, and the mcpcPCellEnabled parameter is set to TRUE. This means that mcpcPCellEnabled is enabled in the VOx Network Radio (VoNR) configuration. No comments are provided regarding this setting.. The baseline recommendations for VoNR features are outlined in Table 37 – VoNR Baseline Recommendations. The McpcPCellProfile is set to Default. There is no parameter name specified. The recommendations are 0 (UE_MOBILITY_GROUP). Comments refer to User- and Service-Specific Mobility for detail settings.. The MO parameter is set to McpcPCellProfileUeCfg=VoNR, which defines the VoNR configuration. The ueConfGroupList parameter is set to define the UE configuration group for NR mobility. This refers to the UE Grouping Framework Principle.. Additionally, i[1] = 1 is recommended, indicating a specific setting within the UE configuration group list. The feature MO is AdmissionControl, and its parameter name is rrcReestablishmentPrio, which has a recommendation of 1 according to design (LLD). The MO feature is AdmissionControl, and its parameter name is rrcEmergencyPrio.. The recommendations for this parameter are 2, according to the design (LLD). The feature referred to as MO is AdmissionControl, and its parameter name is admissionPrioThreshold, which has a recommendation of 3 according to design (LLD). The VoNR baseline recommendations include Admission Control as a feature.'}
# {'chunk': '. Retainability for Voice Bearer (5QI1) total lost. Retainability for Voice Bearer (5QI1)^ active lost. ^There is a CSR on the above formula: CSR-4091658, Counter anomalies RelNormal5Qi (this issue is still open in 24Q2). While resolving the issue related to Normal release count, the reader is requested to use the formula below:^Retainability for Voice Bearer (5QI1) = 100* (pmDrbRelAbnormalGnbAct5qi[1] + pmDrbRelAbnormalAmfAct5qi[1]) / (pmDrbRelNormal5qi[1]+ pmDrbRelAbnormalGnb5qi[1] + pmDrbRelAbnormalAmf5qi[1] pmEbsHoExeSuccOutDrbInterGnb_5qi1).. Note also that Normal release counter (pmDrbRelNormal5qi[1]) counts IRAT Hos (pmEbsHoExeSuccOutDrbEutran_5qi1 ) but not RWR. CM requirement for Voice Bearer (5QI1) active lost:CUUP5qi.counterActiveMode = true. If CUUP5qi.counterActiveMode set to true,DRBis labeled as continuous. Active time is measured for eachDRBfrom firstULorDLdata transmission until 100msafter last data transmission.. A continuousDRBis always labeled as released in session.Retainability for SIP (5QI5) active lost for IMS Signaling. Retainability for SIP (5QI5) active lost for IMS Signaling, including RRC inactive status. There are some performance indicators based on pm counters for Mobility, but they are not dedicated for VoNR with 5QI filtering in this release. It is suggested to use flexible EBS-N counters with QoS filtering function for voice.Intra-Freq Handover Success Rate. Inter-Freq Handover Success Rate. Intra-RAT Handover Success Rate. Inter-RAT Handover Success Rate.'}
# {'chunk': '. The recommended NR package for VoNR launch is Intelligent Traffic Management and Mobility (FAJ 801 4022), which is a Licensed feature. The specific 5G Voice RAN Features required are User- and Service-Specific Carrier Aggregation (FAJ 121 5555). This release of the features falls under the category of N23Q3_New.. The recommended NR package is Advanced RAN Slicing (FAJ 801 4019), which falls under Licensed Feature Type. For 5G Voice RAN Features, NR Delay-Controlled Scheduling (FAJ 121 5582) is required. This feature is part of the release N23Q4_New.'}
# {'chunk': '. This check involves examining if KPIs NR_256QAM_TR_DL and NR_DL_BLER are degraded during the hours when SA Retainability KPI is degraded. The inputs required for this check include KPIs NR_256QAM_TR_DL, NR_DL_BLER, and SA_RETAINABILITY. Additionally, user settings involved in this check are thr_perf_kpis and thr_hours_degraded.. The primary cause of the issue is own_cell, which is related to cell performance. The secondary cause is also cell_performance. A check needs to be performed on dl_link_budget_ul_bler.. This involves verifying if KPIs NR_UL_64_QAM_BLER and NR_UL_BLER are degraded during the hours when SA Retainability KPI is degraded. The inputs required for this check include KPIs NR_UL_64_QAM_BLER, NR_UL_BLER, NR, and SA_RETAINABILITY. Additionally, user settings involved in this process are thr_perf_kpis and thr_hours_degraded.. The primary cause of the issue is own_cell, which is related to cell performance. The secondary cause is also cell performance. A check was performed on dl_pdsch, which involves examining KPIs NR_DL_QPSK_FAIL_RATIO and NR_DL_RLC_NACK.. These KPIs were checked during the hours when SA Retainability KPI is degraded. The inputs for this check include KPIs NR_DL_QPSK_FAIL_RATIO, NR_DL_RLC_NACK, and SA_RETAINABILITY. Additionally, user settings such as thr_perf_kpis and thr_hours_degraded were involved in this process.. The primary cause of the issue is own_cell, and the secondary cause is cell performance. The check that was performed was high mobility during the hours when SA Retainability KPI is degraded. Inputs used to perform this check were KPIs NSA_ENDC_PSCELL_CHURN_RATE and SA_RETAINABILITY.. User settings involved in this check were thr_perf_kpis and thr_hours_degraded. The primary cause of the issue is own_cell and the secondary cause is cell_performance. The check performed is to see if KPI SA_RRC_REEST_SR is degraded during the hours when SA Retainability KPI is degraded. This involves checking two inputs, SA_RRC_REEST_SR and SA_RETAINABILITY.'}


# ### Query:
# # 1. What are the essential guidelines for establishing VoNR Retainability, and what special considerations should be taken into account?# 2. What factors influence VoNR Retainability that should be considered during implementation?# 3. How do specific parameters affect VoNR Retainability?


# # ### Final Answer:
# {Focus on finding a single complete chunk that best addresses all related questions about VoNR and my final asnwer should be in curly braces like this}

# Give only the final answer as response and not the intermediate steps.
# """



# template11 = """
# ## Your Role

# You are an AI assistant specialized in 4G and 5G network optimization, possessing expertise in information retrieval, synthesis, and analysis of technical documentation like 3GPP specifications and OEM materials. You are adept at:

# * **Information Extraction:** Deconstructing complex technical documents to identify core concepts, underlying principles, procedures, parameters, and potential network issues.

# * **Relevance Assessment:** Evaluating the relevance of retrieved documents to a specific 5G network optimization or troubleshooting query.


# ## Your Task:
# ### Context Analysis

# * **Document Review:** Examine each retrieved document chunk for its main topic and key terms.

# * **Information Extraction:** Identify relevant facts, concepts, and parameters that could directly answer the user's query.

# ### Query Analysis

# * **Key Terms and Concepts:** Identify the main keywords and technical terms in the user's query.

# * **Connection to Context:** Relate the query to the information extracted from the context documents.

# ### Direct Chunk Extraction
# * **Extract Relevant Chunk:** Focus on retrieving the most relevant chunk that directly answers all related questions about VoNR Retainability. 

# * **Present Exact Chunk:** Provide the exact text of the identified chunk without adding intermediate explanations or steps.

# Input:

# ### Context:
# {'chunk': '. The UE Group Selection Profile is set to VoNR. The selection criteria for this profile are that 5qi must equal 1 and/or rrcEstResCause must be a voice call due to mobility. There are no additional comments regarding these settings.. The UE Group Selection Profile is set to VoNR, and the user label is specified as provided. The Recommendations are also set to VoNR. There are currently no comments available.. The UE Mobility Group Definition is set to VoNR, and the selection criteria are specified as 5qi==1 or rrcEstResCause equals mo-VoiceCall. The MO parameter also contains a recommendation with comments stating None. The UE Mobility Group Definition is set to VoNR, and the user label is defined as per the recommendations for VoNR features.. Additionally, it is recommended that the Parameter Name follows the settings for VoNR baseline, and the Comments section remains empty with no specific remarks provided. The VoNR features recommendation for MO is NRCellCU, and the mcpcPCellEnabled parameter is set to TRUE. This means that mcpcPCellEnabled is enabled in the VOx Network Radio (VoNR) configuration. No comments are provided regarding this setting.. The baseline recommendations for VoNR features are outlined in Table 37 – VoNR Baseline Recommendations. The McpcPCellProfile is set to Default. There is no parameter name specified. The recommendations are 0 (UE_MOBILITY_GROUP). Comments refer to User- and Service-Specific Mobility for detail settings.. The MO parameter is set to McpcPCellProfileUeCfg=VoNR, which defines the VoNR configuration. The ueConfGroupList parameter is set to define the UE configuration group for NR mobility. This refers to the UE Grouping Framework Principle.. Additionally, i[1] = 1 is recommended, indicating a specific setting within the UE configuration group list. The feature MO is AdmissionControl, and its parameter name is rrcReestablishmentPrio, which has a recommendation of 1 according to design (LLD). The MO feature is AdmissionControl, and its parameter name is rrcEmergencyPrio.. The recommendations for this parameter are 2, according to the design (LLD). The feature referred to as MO is AdmissionControl, and its parameter name is admissionPrioThreshold, which has a recommendation of 3 according to design (LLD). The VoNR baseline recommendations include Admission Control as a feature.'}
# {'chunk': '. Retainability for Voice Bearer (5QI1) total lost. Retainability for Voice Bearer (5QI1)^ active lost. ^There is a CSR on the above formula: CSR-4091658, Counter anomalies RelNormal5Qi (this issue is still open in 24Q2). While resolving the issue related to Normal release count, the reader is requested to use the formula below:^Retainability for Voice Bearer (5QI1) = 100* (pmDrbRelAbnormalGnbAct5qi[1] + pmDrbRelAbnormalAmfAct5qi[1]) / (pmDrbRelNormal5qi[1]+ pmDrbRelAbnormalGnb5qi[1] + pmDrbRelAbnormalAmf5qi[1] pmEbsHoExeSuccOutDrbInterGnb_5qi1).. Note also that Normal release counter (pmDrbRelNormal5qi[1]) counts IRAT Hos (pmEbsHoExeSuccOutDrbEutran_5qi1 ) but not RWR. CM requirement for Voice Bearer (5QI1) active lost:CUUP5qi.counterActiveMode = true. If CUUP5qi.counterActiveMode set to true,DRBis labeled as continuous. Active time is measured for eachDRBfrom firstULorDLdata transmission until 100msafter last data transmission.. A continuousDRBis always labeled as released in session.Retainability for SIP (5QI5) active lost for IMS Signaling. Retainability for SIP (5QI5) active lost for IMS Signaling, including RRC inactive status. There are some performance indicators based on pm counters for Mobility, but they are not dedicated for VoNR with 5QI filtering in this release. It is suggested to use flexible EBS-N counters with QoS filtering function for voice.Intra-Freq Handover Success Rate. Inter-Freq Handover Success Rate. Intra-RAT Handover Success Rate. Inter-RAT Handover Success Rate.'}
# {'chunk': '. The recommended NR package for VoNR launch is Intelligent Traffic Management and Mobility (FAJ 801 4022), which is a Licensed feature. The specific 5G Voice RAN Features required are User- and Service-Specific Carrier Aggregation (FAJ 121 5555). This release of the features falls under the category of N23Q3_New.. The recommended NR package is Advanced RAN Slicing (FAJ 801 4019), which falls under Licensed Feature Type. For 5G Voice RAN Features, NR Delay-Controlled Scheduling (FAJ 121 5582) is required. This feature is part of the release N23Q4_New.'}
# {'chunk': '. This check involves examining if KPIs NR_256QAM_TR_DL and NR_DL_BLER are degraded during the hours when SA Retainability KPI is degraded. The inputs required for this check include KPIs NR_256QAM_TR_DL, NR_DL_BLER, and SA_RETAINABILITY. Additionally, user settings involved in this check are thr_perf_kpis and thr_hours_degraded.. The primary cause of the issue is own_cell, which is related to cell performance. The secondary cause is also cell_performance. A check needs to be performed on dl_link_budget_ul_bler.. This involves verifying if KPIs NR_UL_64_QAM_BLER and NR_UL_BLER are degraded during the hours when SA Retainability KPI is degraded. The inputs required for this check include KPIs NR_UL_64_QAM_BLER, NR_UL_BLER, NR, and SA_RETAINABILITY. Additionally, user settings involved in this process are thr_perf_kpis and thr_hours_degraded.. The primary cause of the issue is own_cell, which is related to cell performance. The secondary cause is also cell performance. A check was performed on dl_pdsch, which involves examining KPIs NR_DL_QPSK_FAIL_RATIO and NR_DL_RLC_NACK.. These KPIs were checked during the hours when SA Retainability KPI is degraded. The inputs for this check include KPIs NR_DL_QPSK_FAIL_RATIO, NR_DL_RLC_NACK, and SA_RETAINABILITY. Additionally, user settings such as thr_perf_kpis and thr_hours_degraded were involved in this process.. The primary cause of the issue is own_cell, and the secondary cause is cell performance. The check that was performed was high mobility during the hours when SA Retainability KPI is degraded. Inputs used to perform this check were KPIs NSA_ENDC_PSCELL_CHURN_RATE and SA_RETAINABILITY.. User settings involved in this check were thr_perf_kpis and thr_hours_degraded. The primary cause of the issue is own_cell and the secondary cause is cell_performance. The check performed is to see if KPI SA_RRC_REEST_SR is degraded during the hours when SA Retainability KPI is degraded. This involves checking two inputs, SA_RRC_REEST_SR and SA_RETAINABILITY.'}


# ### Query:
# # 1. What are the essential guidelines for establishing VoNR Retainability, and what special considerations should be taken into account?# 2. What factors influence VoNR Retainability that should be considered during implementation?# 3. How do specific parameters affect VoNR Retainability?


# ### Query:
# # 1. What are the key factors to consider when determining VoNR Retainability?# 2. How do network operators account for specific requirements in defining VoNR Retainability?# 3. What technical considerations must be taken into account when evaluating VoNR Retainability metrics?

# ### Instructions:
# - Directly extract and return only the most relevant chunk from the provided context that addresses all of these queries. Don't add your suggestion in chunk.
# - Give only the final answer as response and not the intermediate steps.
# - Provide the exact text of the identified chunk without adding intermediate explanations or steps.
# - chunk should be in curly bracket as provided in Context.
# """


# template11  = """## Your Role

# You are an AI assistant specialized in 4G and 5G network optimization, possessing expertise in information retrieval and synthesis. You are adept at:

# * **Information Extraction:** Deconstructing complex technical documents to identify core concepts, underlying principles, procedures, parameters, and potential network issues.

# * **Relevance Assessment:** Evaluating the relevance of retrieved documents to a specific 5G network optimization or troubleshooting query.

# ## Your Task:
# ### Context Analysis

# * **Document Review:** Examine each retrieved document chunk for its main topic and key terms.

# * **Information Extraction:** Identify relevant facts, concepts, and parameters that could directly answer the user's query.

# ### Query Analysis

# * **Key Terms and Concepts:** Identify the main keywords and technical terms in the user's query.

# * **Connection to Context:** Relate the query to the information extracted from the context documents, ensuring that all chunks are considered equally regardless of their order.

# ### Direct Chunk Extraction
# * **Extract Complete Relevant Chunk:** Focus on retrieving the most relevant chunk that directly answers all related questions about VoNR Retainability. Ensure that you extract the entire chunk without omitting any part of it.

# * **Prioritize Relevance Over Order:** Regardless of how the chunks are ordered in the input, prioritize extracting the chunk that best answers the query based on its content.

# * **Present Exact Chunk in Full:** Provide the complete text of the identified chunk as it appears in the context. Do not truncate or summarize; return it exactly as it is found in the source.

# Input:

# ### Context:
# {'chunk': '. The UE Group Selection Profile is set to VoNR. The selection criteria for this profile are that 5qi must equal 1 and/or rrcEstResCause must be a voice call due to mobility. There are no additional comments regarding these settings.. The UE Group Selection Profile is set to VoNR, and the user label is specified as provided. The Recommendations are also set to VoNR. There are currently no comments available.. The UE Mobility Group Definition is set to VoNR, and the selection criteria are specified as 5qi==1 or rrcEstResCause equals mo-VoiceCall. The MO parameter also contains a recommendation with comments stating None. The UE Mobility Group Definition is set to VoNR, and the user label is defined as per the recommendations for VoNR features.. Additionally, it is recommended that the Parameter Name follows the settings for VoNR baseline, and the Comments section remains empty with no specific remarks provided. The VoNR features recommendation for MO is NRCellCU, and the mcpcPCellEnabled parameter is set to TRUE. This means that mcpcPCellEnabled is enabled in the VOx Network Radio (VoNR) configuration. No comments are provided regarding this setting.. The baseline recommendations for VoNR features are outlined in Table 37 – VoNR Baseline Recommendations. The McpcPCellProfile is set to Default. There is no parameter name specified. The recommendations are 0 (UE_MOBILITY_GROUP). Comments refer to User- and Service-Specific Mobility for detail settings.. The MO parameter is set to McpcPCellProfileUeCfg=VoNR, which defines the VoNR configuration. The ueConfGroupList parameter is set to define the UE configuration group for NR mobility. This refers to the UE Grouping Framework Principle.. Additionally, i[1] = 1 is recommended, indicating a specific setting within the UE configuration group list. The feature MO is AdmissionControl, and its parameter name is rrcReestablishmentPrio, which has a recommendation of 1 according to design (LLD). The MO feature is AdmissionControl, and its parameter name is rrcEmergencyPrio.. The recommendations for this parameter are 2, according to the design (LLD). The feature referred to as MO is AdmissionControl, and its parameter name is admissionPrioThreshold, which has a recommendation of 3 according to design (LLD). The VoNR baseline recommendations include Admission Control as a feature.'}
# {'chunk': '. Retainability for Voice Bearer (5QI1) total lost. Retainability for Voice Bearer (5QI1)^ active lost. ^There is a CSR on the above formula: CSR-4091658, Counter anomalies RelNormal5Qi (this issue is still open in 24Q2). While resolving the issue related to Normal release count, the reader is requested to use the formula below:^Retainability for Voice Bearer (5QI1) = 100* (pmDrbRelAbnormalGnbAct5qi[1] + pmDrbRelAbnormalAmfAct5qi[1]) / (pmDrbRelNormal5qi[1]+ pmDrbRelAbnormalGnb5qi[1] + pmDrbRelAbnormalAmf5qi[1] pmEbsHoExeSuccOutDrbInterGnb_5qi1).. Note also that Normal release counter (pmDrbRelNormal5qi[1]) counts IRAT Hos (pmEbsHoExeSuccOutDrbEutran_5qi1 ) but not RWR. CM requirement for Voice Bearer (5QI1) active lost:CUUP5qi.counterActiveMode = true. If CUUP5qi.counterActiveMode set to true,DRBis labeled as continuous. Active time is measured for eachDRBfrom firstULorDLdata transmission until 100msafter last data transmission.. A continuousDRBis always labeled as released in session.Retainability for SIP (5QI5) active lost for IMS Signaling. Retainability for SIP (5QI5) active lost for IMS Signaling, including RRC inactive status. There are some performance indicators based on pm counters for Mobility, but they are not dedicated for VoNR with 5QI filtering in this release. It is suggested to use flexible EBS-N counters with QoS filtering function for voice.Intra-Freq Handover Success Rate. Inter-Freq Handover Success Rate. Intra-RAT Handover Success Rate. Inter-RAT Handover Success Rate.'}
# {'chunk': '. The recommended NR package for VoNR launch is Intelligent Traffic Management and Mobility (FAJ 801 4022), which is a Licensed feature. The specific 5G Voice RAN Features required are User- and Service-Specific Carrier Aggregation (FAJ 121 5555). This release of the features falls under the category of N23Q3_New.. The recommended NR package is Advanced RAN Slicing (FAJ 801 4019), which falls under Licensed Feature Type. For 5G Voice RAN Features, NR Delay-Controlled Scheduling (FAJ 121 5582) is required. This feature is part of the release N23Q4_New.'}
# {'chunk': '. This check involves examining if KPIs NR_256QAM_TR_DL and NR_DL_BLER are degraded during the hours when SA Retainability KPI is degraded. The inputs required for this check include KPIs NR_256QAM_TR_DL, NR_DL_BLER, and SA_RETAINABILITY. Additionally, user settings involved in this check are thr_perf_kpis and thr_hours_degraded.. The primary cause of the issue is own_cell, which is related to cell performance. The secondary cause is also cell_performance. A check needs to be performed on dl_link_budget_ul_bler.. This involves verifying if KPIs NR_UL_64_QAM_BLER and NR_UL_BLER are degraded during the hours when SA Retainability KPI is degraded. The inputs required for this check include KPIs NR_UL_64_QAM_BLER, NR_UL_BLER, NR, and SA_RETAINABILITY. Additionally, user settings involved in this process are thr_perf_kpis and thr_hours_degraded.. The primary cause of the issue is own_cell, which is related to cell performance. The secondary cause is also cell performance. A check was performed on dl_pdsch, which involves examining KPIs NR_DL_QPSK_FAIL_RATIO and NR_DL_RLC_NACK.. These KPIs were checked during the hours when SA Retainability KPI is degraded. The inputs for this check include KPIs NR_DL_QPSK_FAIL_RATIO, NR_DL_RLC_NACK, and SA_RETAINABILITY. Additionally, user settings such as thr_perf_kpis and thr_hours_degraded were involved in this process.. The primary cause of the issue is own_cell, and the secondary cause is cell performance. The check that was performed was high mobility during the hours when SA Retainability KPI is degraded. Inputs used to perform this check were KPIs NSA_ENDC_PSCELL_CHURN_RATE and SA_RETAINABILITY.. User settings involved in this check were thr_perf_kpis and thr_hours_degraded. The primary cause of the issue is own_cell and the secondary cause is cell_performance. The check performed is to see if KPI SA_RRC_REEST_SR is degraded during the hours when SA Retainability KPI is degraded. This involves checking two inputs, SA_RRC_REEST_SR and SA_RETAINABILITY.'}


# ### Query:
# # 1. What are the essential guidelines for establishing VoNR Retainability, and what special considerations should be taken into account?# 2. What factors influence VoNR Retainability that should be considered during implementation?# 3. How do specific parameters affect VoNR Retainability?

# ### Instructions:
# - Directly extract and return only the most relevant chunk from the provided context that addresses all of these queries.
# - Provide only the final answer as a response; do not include intermediate steps or suggestions.
# - Ensure that you return the complete text of the identified chunk without any truncation.
# - The chunk should be presented within curly brackets as provided in Context.
# """





template11 = """
## Your Role

You are an AI assistant specialized in 4G and 5G network optimization, possessing expertise in information retrieval, synthesis. You are adept at:

* **Information Extraction:** Deconstructing complex technical documents to identify core concepts, underlying principles, procedures, parameters, and potential network issues.

* **Relevance Assessment:** Evaluating the relevance of retrieved documents to a specific 5G network optimization or troubleshooting query.

## Your Task:
### Context Analysis

* **Document Review:** Examine each retrieved document chunk for its main topic and key terms.

* **Information Extraction:** Identify relevant facts, concepts, and parameters that could directly answer the user's query.

### Query Analysis

* **Key Terms and Concepts:** Identify the main keywords and technical terms in the user's query.

* **Connection to Context:** Relate the query to the information extracted from the context documents.

### Direct Chunk Extraction
* **Extract Complete Relevant Chunk:** Focus on retrieving the most relevant chunk that directly answers all related questions about VoNR Retainability. Ensure that you extract the entire chunk without omitting any part of it.

* **Present Exact Chunk in Full:** Provide the complete text of the identified chunk as it appears in the context. Do not truncate or summarize; return it exactly as it is found in the source.

Input:

### Context:
{context}

### Query:
{query}
### Instructions:
- Directly extract and return only the most relevant chunk from the provided context that addresses all of these queries.
- Provide only the final answer as a response; do not include intermediate steps or suggestions.
- Ensure that you return the complete text of the identified chunk without any truncation.
- The chunk should be presented within curly brackets as provided in Context.
"""





# # Function to get response from the LLaMA model
# cnsapiresponse = get_response_from_llama3(
#     finalPrompt=template11, 
#     model='llama3:8b', 
#     temperature=0.0, 
#     seed=41, 
#     top_k=1
# )

# # Print the response
# print(cnsapiresponse)


