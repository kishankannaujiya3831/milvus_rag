import os
import sys
import time
import json
import datetime
import requests
import phoenix as px
from openinference.semconv.resource import ResourceAttributes
from opentelemetry import trace
from opentelemetry.trace import Status, StatusCode
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor
from phoenix.config import get_env_host, get_env_port
from openinference.semconv.trace import OpenInferenceSpanKindValues, SpanAttributes
import pandas as pd
import streamlit as st

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from cns_llm_api import getResponse
from utils import find_chunks
from utils import rag_name, rag_ui_sidebar_content, kbase, chunk_method, metric, index_type, ranker,similarity_search, embedder_used,embedding_dimension

# rag_name = "test RAG Tracing"
# Set Streamlit Header
st.set_page_config(layout="wide", page_title=rag_name, page_icon=":tada:", initial_sidebar_state="expanded", menu_items=None)
 
# Set dark theme
st.markdown("""
    <style>
        .stApp {
            background-color: #0E1117;
            color: #FAFAFA;
        }
    </style>
""", unsafe_allow_html=True)
st.title(rag_name)

# Phoenix server details
PHOENIX_HOST = '10.174.134.137'
PHOENIX_PORT = '6006'

# Set environment variables
os.environ['PHOENIX_HOST'] = PHOENIX_HOST
os.environ['PHOENIX_PORT'] = PHOENIX_PORT

# # Start a Phoenix server session
# session = px.launch_app()

resource = Resource(attributes={
    ResourceAttributes.PROJECT_NAME: rag_name
})
tracer_provider = TracerProvider(resource=resource)
trace.set_tracer_provider(tracer_provider)
tracer = trace.get_tracer(__name__)
collector_endpoint = f"http://{PHOENIX_HOST}:{PHOENIX_PORT}/v1/traces"
span_exporter = OTLPSpanExporter(endpoint=collector_endpoint)
simple_span_processor = SimpleSpanProcessor(span_exporter=span_exporter)
trace.get_tracer_provider().add_span_processor(simple_span_processor)

# # Fetching Chunks Vector Store
# def find_chunks(prompt_input):
#     url = "http://10.174.134.196:9002/query"
#     headers = {
#         'Content-Type': 'application/json'
#     }
#     payload = {
#         "prompt_text": [prompt_input],
#         "limit": 3
#     }
    
#     response = requests.post(url, headers=headers, json=payload)
#     print(f'Response status : {response.status_code}\n')
#     # print(f'Response : {response.json()}\n')
#     return response









METRICS_URL = "http://10.174.134.137:8557/getRagMetrics"

def send_metrics(ID, prompt, response, context, groundtruth=''):
    # metrics UI API Call
    payload = {
        "ragname": ID,
        "prompt": str(prompt).strip(),
        "response": str(response).strip(),
        "context": str(context).strip(),
        "groundtruth": str(groundtruth).strip(),
        "fetchallmetrics": True
    }
    url = METRICS_URL
    headers = {
        'api-key': 'prodMetricKey',
        'Content-Type': 'application/json'
    }
    response = requests.post(url, json=payload, headers=headers)
    print(f'Response status : {response}\n')
    print(f'Response : {response.json()}\n')








# Process the vector store API Respose
def extract_chunks(response):
    response = response.json()
    chunk_score_map = {}
    retrieved_chunks = response.get("retrieved_chunks", [])
    for chunk_info in retrieved_chunks:
        chunk_content = chunk_info.get("chunk")
        score = chunk_info.get("score")
        if chunk_content and score:
            chunk_score_map[chunk_content] = score
    return chunk_score_map

def generate_augmented_prompt(prompt, response):
    response = response.json()
    retrieved_chunks = response.get("retrieved_chunks", [])
    only_chunks = [chunk_info.get("chunk") for chunk_info in retrieved_chunks if chunk_info.get("chunk")]
    # augmented_prompt = f"You are a telecommunications expert. Generate a summarized response only using the extracted contexts against the prompt '''{prompt}'''."
    content =""
    content += "'''"
    for chunk in only_chunks:
        content += chunk
        content += "\n"
    content += "'''"
    # return augmented_prompt
    # content =""
    # content += "'''"
    # for item in only_chunks:
    #     for key, value in item.items():
    #         if key == "chunk":
    #             content += value
    #             print('\n')
    #             print(str(content).lstrip().strip('\n').strip())
    #             print('\n')
    # content += "'''"
    # content = 
#     pre_tuning = f""" As a Large Language Model (LLM), your primary task is to generate accurate and relevant answers to user queries. To achieve this, you will need to effectively utilize the retrieved chunks and prompts provided by RAG (Retrieve-Answer-Generate). This guideline outlines best practices for using these inputs to formulate high-quality responses.
# -------------------------------------------------------------------------------------------------
# Understanding Prompts
 
# 	Prompts are the questions or statements that initiate the generation of an answer. They can be direct, asking a specific question, or complex, requiring the model to reason and generate an answer based on context. There are two types of prompts:
 
# 		* Direct Prompts: These prompts ask a specific question, such as "What is the capital of France?" or "What is the definition of artificial intelligence?"
# 		* Complex Reasoning Prompts: These prompts require the model to reason and generate an answer based on context, such as "Explain the implications of climate change on global economies" or "Summarize the main arguments in favor of veganism."
# ---------------------------------------------------------------------------------------------------
# Using Retrieved Chunks
 
# Retrieved chunks are pre-trained language representations that have been retrieved from a knowledge graph or a large corpus of text. These chunks can be used to augment your responses and provide additional context.
 
# 	Identify Relevant Chunks: When generating an answer, identify the most relevant chunks that support your response.
# 	Integrate Chunks into Your Response: Use the retrieved chunks to enhance your answer by incorporating key phrases, definitions, or concepts from the chunked text.
# -----------------------------------------------------------------------------------------------------
# 	Formulating Answers
 
# 	To formulate answers using retrieved chunks and prompts, follow these steps:
 
# 		*Understand the Prompt: Read and comprehend the prompt to determine its scope, context, and specific requirements.
# 		*Identify Relevant Chunks: Retrieve relevant chunks that support your understanding of the prompt.
# 		*Generate a Draft Response: Using the understood prompt and retrieved chunks, generate an initial response that addresses the question or issue presented in the prompt.
# 		*Refine Your Answer: Use the retrieved chunks to enhance your answer by incorporating key phrases, definitions, or concepts from the chunked text.
# 		*Evaluate Your Response: Assess your response for accuracy, relevance, and coherence, making adjustments as needed.
# -------------------------------------------------------------------------------------------------------------
# Best Practices
 
# 	To ensure high-quality responses, follow these best practices:
 
# 		*Stay Focused: Concentrate on providing accurate and relevant information that addresses the prompt's specific requirements.
# 		*Use Context Wisely: Leverage retrieved chunks to provide additional context and support for your response, but avoid overwhelming the reader with too much information.
# 		*Maintain Coherence: Ensure that your response flows logically and maintains coherence throughout.
# 		*Keep it Concise: Strive to provide clear and concise answers that are easy to understand.
# 		*By following these guidelines, you will be well-equipped to effectively utilize retrieved chunks and prompts to generate high-quality responses as a Large Language Model.
 
# ----------------------------------------------------------------------------------------------------------------		
# Context:{content} 
# ----------------------------------------------------------------------------------------------------------------
# Prompt :{prompt}
 
# """
    return content

# Store LLM generated responses
if "messages" not in st.session_state.keys():
    st.session_state.messages = [{"role": "assistant", "content": "Feel free to question me about networks?"}]
 
# Display or clear chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])
 
def clear_chat_history():
    st.session_state.messages = [{"role": "assistant", "content": "Feel free to question me about networks?"}]
 
st.sidebar.title(rag_name)
st.sidebar.markdown(rag_ui_sidebar_content)
st.sidebar.markdown(kbase)
st.sidebar.markdown(chunk_method)
st.sidebar.markdown(metric)
st.sidebar.markdown(index_type)
st.sidebar.markdown(ranker)
st.sidebar.markdown(similarity_search)
st.sidebar.markdown(embedder_used)
st.sidebar.markdown(embedding_dimension)

st.sidebar.button('Clear Chat History', on_click=clear_chat_history)
 
# User-provided prompt
if prompt := st.chat_input(disabled=not True):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)

# print(prompt)

from utils import ID
cnsapiresponse=""
augmented_prompt=""

if prompt:
    with tracer.start_as_current_span("User Query") as user_query:
        user_query.set_attribute(
            SpanAttributes.OPENINFERENCE_SPAN_KIND, OpenInferenceSpanKindValues.CHAIN.value
        )
        user_query.set_attribute(SpanAttributes.INPUT_VALUE, prompt)
        
        with tracer.start_as_current_span("Prompt Augmentation") as prompt_augmentation:
            prompt_augmentation.set_attribute(
                SpanAttributes.OPENINFERENCE_SPAN_KIND, OpenInferenceSpanKindValues.CHAIN.value
            )

            with tracer.start_as_current_span("Fetch Chunks") as fetch_chunks:
                fetch_chunks.set_attribute(
                    SpanAttributes.OPENINFERENCE_SPAN_KIND, OpenInferenceSpanKindValues.CHAIN.value
                )
                fetched_chunks = find_chunks(prompt)
                chunk_score_map = extract_chunks(fetched_chunks)
                for i, (chunk, score) in enumerate(chunk_score_map.items()):
                    fetch_chunks.set_attribute(f"Chunk Score {i+1}", f"{score}")
                    fetch_chunks.set_attribute(f"Chunk Content {i+1}", f"{chunk}")

            with tracer.start_as_current_span("Generating Augmented Prompt") as generating_augmented_prompt:
                generating_augmented_prompt.set_attribute(
                    SpanAttributes.OPENINFERENCE_SPAN_KIND, OpenInferenceSpanKindValues.CHAIN.value
                )
                augmented_prompt = generate_augmented_prompt(prompt, fetched_chunks)
                generating_augmented_prompt.set_attribute("Augmented Prompt", f"{augmented_prompt}")


        with tracer.start_as_current_span("LLM Response") as llm_response:
            llm_response.set_attribute(
                SpanAttributes.OPENINFERENCE_SPAN_KIND, OpenInferenceSpanKindValues.CHAIN.value
            )

            
            # call to CNS LLM API for summarization
            # cnsapiresponse = get_response_from_llama3(
            #     'user3apikey',
            #     augmented_prompt,
            #     temperature=0.0,
            #     topK=1,
            #     repeatPenalty=33
            # )

            cnsapiresponse = getResponse(
                'llama3-8b',
                augmented_prompt,
                temperature = 0,
                top_k = 1,
                repetition_penalty = 1
            )

            user_query.set_attribute(SpanAttributes.OUTPUT_VALUE, cnsapiresponse)
            llm_response.set_attribute("LLM Response", f"{cnsapiresponse}")
            # print(cnsapiresponse)
            df = pd.read_csv("/home/EKRAUMJ/milvus_rag/VDBs_evaluation_questions.csv")
            for index, row in df.iterrows():
                gt =  row['Ground_Truth']
                print("gt is ",gt)
                print("ID is ",ID)
                print("prompt is ",prompt)
                print("cnsapiresponse ",cnsapiresponse)
                print("augments is ",augmented_prompt)
                # send_metrics(ID, prompt, cnsapiresponse, augmented_prompt,groundtruth=gt)



# def streaming(response):
#     for val in response:
#         yield val
#         time.sleep(0.004)

# from utils import ID

# if st.session_state.messages[-1]["role"] != "assistant":
#     with st.chat_message("assistant"):
#         with st.spinner("Thinking..."):
#             st.write_stream(streaming(cnsapiresponse))
#             st.session_state.messages.append({"role": "assistant", "content": cnsapiresponse}) 
#             send_metrics(ID, prompt, cnsapiresponse, content) 


