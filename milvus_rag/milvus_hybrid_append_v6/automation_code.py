import os
import sys
import networkx as nx
import matplotlib.pyplot as plt
import time
import re

# Assuming the LLM API is in the parent directory
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from cns_llm_api import get_response_from_llama3

# Define telecom keywords for keyword identification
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

questions = [
    "What is the impact of ESS configuration on LTE performance?",
    "How does VoNR influence user experience?",
    "Explain the optimization of PDCCH in 5G networks."
    "What are the special considerations for defining the VoNR Retainability?"
]



# import re
# import json

# def parse_and_categorize_questions(questions):
#     categorized_questions = []
#     for question in questions:
#         # Detailed augmented prompt with structured format
#         augmented_prompt = '''
#         ## Your Role

#         You are an AI assistant specialized in 4G and 5G network optimization, with expertise in analyzing technical documents like 3GPP specifications and OEM materials. You excel at:

#         * **Information Extraction:** Identifying core concepts, procedures, parameters, and network issues in technical documents.
#         * **Relevance Assessment:** Determining document relevance to network optimization or troubleshooting queries.
#         * **Information Sufficiency:** Assessing completeness of information to address the query, hypothesizing any missing details.
#         * **Contextualization:** Relating information to the specific query context, emphasizing key details.
#         * **Answer Synthesis:** Combining multiple information sources to formulate accurate answers, using deductive, abductive, and inductive reasoning.
#         * **Troubleshooting Expertise:** Analyzing network issues and proposing solutions based on 3GPP and OEM documentation.
#         * **Deep Domain Knowledge:** Applying knowledge of mobile networks to tackle questions on optimization and performance issues.

#         ## Your Task:
#         * Classify questions by themes
#         * Below are few-shot examples:

#         [query = "What is the impact of LTE Physical Downlink Control Channel (PDCCH) Control Format Indicator (CFI) handling on ESS performance?"
#         classify = ["Network Configuration Impact", "Performance Analysis"]
#         query = "What is the negligible change observed in CQI Excellent rate% 'before and after the feature activation?"
#         classify = ["Feature Activation"]]

#         **Here is my Query**
#         Input:
#         query = "{query}"

#         output:
#         classify = []

#         Give only the final answer as response and not the intermediate steps.
#         '''
        
#         # Format the prompt with the current question
#         formatted_prompt = augmented_prompt.format(query=question)
        
#         # Execute API call with the formatted prompt
#         cnsapiresponse = get_response_from_llama3(finalPrompt=formatted_prompt, model='llama3:8b')
        
#         print("cnsapiresponse:", cnsapiresponse)
#         print("cnsapiresponse type:", type(cnsapiresponse))
        
#         # Since response is a string formatted as a list, we can parse it directly
#         try:
#             # Convert the string response to a list
#             category = json.loads(cnsapiresponse)
#         except json.JSONDecodeError:
#             # Default to "General" if parsing fails
#             category = ['General']
        
#         categorized_questions.append((question, category))
    
#     return categorized_questions

# # Step 1: Extract entities and dependencies from responses
# def extract_entities_and_dependencies(categorized_questions):
#     entities_and_dependencies = []
#     for question, category in categorized_questions:
#         # Define the prompt with structured format for entity and dependency extraction
#         augmented_prompt = f"""
#         ## Your Role
        
#         You are an AI assistant specializing in 4G and 5G telecom networks, with expertise in analyzing key telecom entities and dependencies. Your task is to identify relevant telecom entities (parameters, features, configurations) and dependencies (relationships) within the provided questions.

#         ## few-shot example:

#         [query = "What happens when epsFbAtSessionSetup is set to INACTIVE, and what impact does it have on VoNR call establishment?"
#         entities = ["epsFbAtSessionSetup", "VoNR call establishment"]
#         dependencies = [{{"src": "epsFbAtSessionSetup", "tgt": "VoNR call establishment", "relation": "impact"}}]

#         query = "What are the implications of losing the 5G service during an LTE handover if inter-site anchoring is not defined?"
#         entities = ["5G service", "LTE handover", "inter-site anchoring"]
#         dependencies = [{{"src": "5G service", "tgt": "LTE handover", "relation": "loss implications"}}, {{"src": "inter-site anchoring", "tgt": "LTE handover", "relation": "requirement"}}]

#         ## Here is my question:
#         Input:
#         query = "{question}"

#         output:
#         entities = []
#         dependencies = []

#         Provide only the entities and dependencies in the specified JSON-like format without additional text.
#         """
#         # augmented_prompt = augmented_prompt.format(question=question)

#         # Execute the API call with the formatted prompt
#         cnsapiresponse = get_response_from_llama3(finalPrompt=augmented_prompt, model='llama3:8b')
#         # print("cnsapiresponse from extract_entities_and_dependencies:", cnsapiresponse)
#         # print("type of cnsapiresponse ",type(cnsapiresponse))
        

#         # Initialize empty lists for entities and dependencies
#         entities = []
#         dependencies = []

#         # Use regex to capture entities and dependencies from the string
#         entities_match = re.search(r'entities\s*=\s*\[(.*?)\]', cnsapiresponse, re.DOTALL)
#         if entities_match:
#             entities = [entity.strip().strip('"') for entity in entities_match.group(1).split(',')]

#         dependencies_match = re.search(r'dependencies\s*=\s*\[(.*?)\]', cnsapiresponse, re.DOTALL)
#         if dependencies_match:
#             dependencies_raw = dependencies_match.group(1).split('},')
#             dependencies = []
#             for dep in dependencies_raw:
#                 dep_match = re.search(r'{"src":\s*"(.+?)",\s*"tgt":\s*"(.+?)",\s*"relation":\s*"(.+?)"}', dep)
#                 if dep_match:
#                     dependencies.append({
#                         "src": dep_match.group(1).strip(),
#                         "tgt": dep_match.group(2).strip(),
#                         "relation": dep_match.group(3).strip()
#                     })

#         # Append the result to the list
#         entities_and_dependencies.append({
#             "question": question,
#             "category": category,
#             "entities": entities,
#             "dependencies": dependencies
#         })
    
#     return entities_and_dependencies

# def query_expansion(entities_and_dependencies):
#     expanded_queries = []
#     for item in entities_and_dependencies:
#         question = item["question"]
#         category = item["category"]
#         entities = item["entities"]
#         dependencies = item["dependencies"]

#         expanded_text = question

#         # Enhanced prompt for extracting synonyms relevant to telecom
#         for entity in entities:
#             augmented_prompt = f"""
#             ## Role and Task Context
#             You are a specialized AI assistant for telecom network optimization and troubleshooting, with expertise in 4G and 5G concepts. You understand critical parameters, features, and configurations, specifically within telecom contexts like ESS, LTE, and VoNR.

#             ### Task:
#             * Identify precise and contextually appropriate synonyms or related terms for the given term within telecom networks.

#             Input:
#             Entity: '{entity}'

#             Provide only relevant synonyms or closely related telecom terms, structured in a concise format.
#             """
            
#             cnsapiresponse = get_response_from_llama3(finalPrompt=augmented_prompt, model='llama3:8b')

#             # Extract synonyms if present
#             synonyms = []
#             if isinstance(cnsapiresponse, str):
#                 synonyms_match = re.search(r'synonyms:\s*\[(.*?)\]', cnsapiresponse)
#                 if synonyms_match:
#                     synonyms = [syn.strip().strip('"') for syn in synonyms_match.group(1).split(',')]
            
#             # Append synonyms to the query text
#             if synonyms:
#                 expanded_text += f" ({', '.join(synonyms)})"

#         # Append dependencies to expanded query text in a structured manner
#         for dependency in dependencies:
#             src, tgt, relation = dependency["src"], dependency["tgt"], dependency["relation"]
#             expanded_text += f". Relation: {src} {relation} {tgt}"

#         # Collect expanded query and related data
#         expanded_queries.append({
#             "question": question,
#             "expanded_query": expanded_text,
#             "sub_queries": dependencies
#         })

#     return expanded_queries

# def main():
#     categorized_questions = parse_and_categorize_questions(questions)



#     entities_and_dependencies = extract_entities_and_dependencies(categorized_questions)
#     print("entities_and_dependencies ", entities_and_dependencies)
#     expanded_queries = query_expansion(entities_and_dependencies)
#     print("expanded_queries", expanded_queries)
#     for query_info in expanded_queries:
#         print("Original Question:", query_info["question"])
#         print("Expanded Query:", query_info["expanded_query"])
#         print("Sub-queries:", query_info["sub_queries"])
#         print("\n")
    

# main()





import re
import json
import logging

# Enable logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def parse_and_categorize_questions(questions):
    categorized_questions = []
    for question in questions:
        # Augmented prompt for categorization
        augmented_prompt = '''
        ## Your Role

        You are an AI assistant specialized in telecom networks. Classify the question by theme.

        **Example**
        [query = "What is the impact of LTE Physical Downlink Control Channel (PDCCH) on ESS performance?"
        classify = ["Network Configuration Impact", "Performance Analysis"]
        
        Here is my Query:
        Input:
        query = "{query}"

        output:
        classify = []
        '''
        
        # Format the prompt with the current question
        formatted_prompt = augmented_prompt.format(query=question)
        
        # Execute API call with the formatted prompt
        cnsapiresponse = get_response_from_llama3(finalPrompt=formatted_prompt, model='llama3:8b')
        
        logging.info(f"cnsapiresponse: {cnsapiresponse}")
        
        # Parse response to categorize
        try:
            category = json.loads(cnsapiresponse)
        except json.JSONDecodeError:
            category = ['General']
        
        categorized_questions.append((question, category))
    
    return categorized_questions

# Step 1: Extract entities and dependencies from responses
def extract_entities_and_dependencies(categorized_questions):
    entities_and_dependencies = []
    for question, category in categorized_questions:
        # Define prompt for entity and dependency extraction
        augmented_prompt = f"""
        You are an AI assistant for telecom networks. Extract entities and dependencies.

        ## Example:
        [query = "What is the impact of epsFbAtSessionSetup on VoNR call establishment?"
        entities = ["epsFbAtSessionSetup", "VoNR call establishment"]
        dependencies = [{{"src": "epsFbAtSessionSetup", "tgt": "VoNR call establishment", "relation": "impact"}}]
        
        Input:
        query = "{question}"

        output:
        entities = []
        dependencies = []
        """
        
        # Execute API call
        cnsapiresponse = get_response_from_llama3(finalPrompt=augmented_prompt, model='llama3:8b')
        
        # Parse entities and dependencies
        entities, dependencies = [], []
        try:
            entities_match = re.search(r'entities\s*=\s*\[(.*?)\]', cnsapiresponse, re.DOTALL)
            dependencies_match = re.search(r'dependencies\s*=\s*\[(.*?)\]', cnsapiresponse, re.DOTALL)
            if entities_match:
                entities = [entity.strip().strip('"') for entity in entities_match.group(1).split(',')]
            if dependencies_match:
                dependencies_raw = dependencies_match.group(1).split('},')
                for dep in dependencies_raw:
                    dep_match = re.search(r'{"src":\s*"(.+?)",\s*"tgt":\s*"(.+?)",\s*"relation":\s*"(.+?)"}', dep)
                    if dep_match:
                        dependencies.append({
                            "src": dep_match.group(1).strip(),
                            "tgt": dep_match.group(2).strip(),
                            "relation": dep_match.group(3).strip()
                        })
        except Exception as e:
            logging.error(f"Error extracting entities/dependencies: {e}")
        
        entities_and_dependencies.append({
            "question": question,
            "category": category,
            "entities": entities,
            "dependencies": dependencies
        })
    
    return entities_and_dependencies

def query_expansion(entities_and_dependencies):
    expanded_queries = []
    entity_synonym_cache = {}

    for item in entities_and_dependencies:
        question = item["question"]
        category = item["category"]
        entities = item["entities"]
        dependencies = item["dependencies"]

        expanded_text = question

        for entity in entities:
            # Check cache for existing synonyms
            if entity in entity_synonym_cache:
                synonyms = entity_synonym_cache[entity]
            else:
                augmented_prompt = f"""
                You are a telecom AI assistant. Provide relevant synonyms for the entity '{entity}'.
                """
                
                cnsapiresponse = get_response_from_llama3(finalPrompt=augmented_prompt, model='llama3:8b')

                synonyms = []
                synonyms_match = re.search(r'synonyms:\s*\[(.*?)\]', cnsapiresponse)
                if synonyms_match:
                    synonyms = [syn.strip().strip('"') for syn in synonyms_match.group(1).split(',')]
                
                # Cache synonyms
                entity_synonym_cache[entity] = synonyms
            
            # Append synonyms to the expanded query
            if synonyms:
                expanded_text += f" ({', '.join(synonyms)})"
        
        # Append dependencies to expanded query text
        for dependency in dependencies:
            src, tgt, relation = dependency["src"], dependency["tgt"], dependency["relation"]
            expanded_text += f". Relation: {src} {relation} {tgt}"

        expanded_queries.append({
            "question": question,
            "expanded_query": expanded_text,
            "sub_queries": dependencies
        })

    return expanded_queries



def main():
    questions = [
        # Example questions for testing
        "What are the special considerations for defining the VoNR Retainability?"
    ]
    
    categorized_questions = parse_and_categorize_questions(questions)
    print("categorized_questions ",categorized_questions)
    entities_and_dependencies = extract_entities_and_dependencies(categorized_questions)
    print("entities_and_dependencies ",entities_and_dependencies)
    expanded_queries = query_expansion(entities_and_dependencies)

    for query_info in expanded_queries:
        print("Original Question:", query_info["question"])
        print("Expanded Query:", query_info["expanded_query"])
        print("Sub-queries:", query_info["sub_queries"])
        print("\n")

if __name__ == "__main__":
    main()
