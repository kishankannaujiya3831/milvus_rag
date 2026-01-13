import os
import sys
import time
from openinference.semconv.resource import ResourceAttributes
from opentelemetry import trace
from opentelemetry.trace import Status, StatusCode
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor
from phoenix.config import get_env_host, get_env_port
from openinference.semconv.trace import OpenInferenceSpanKindValues, SpanAttributes

import streamlit as st

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from cns_llm_api import get_response_from_llama3
from utils import rag_name
from utils import find_chunks, isEvalQuestion
from utils import rag_ui_sidebar_content, kbase, chunk_method, metric, index_type, ranker, embedder_used, rag_ID,chunk_version
from prompt_template import template1, template2, template3
from core_focus import template
from check import template11
from breakdown import templateb
from sendMetrics import send_metrics
import re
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
PHOENIX_HOST = '10.174.134.110'
PHOENIX_PORT = '6006'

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

# def generate_augmented_prompt(prompt, response):
#     response = response.json()
#     retrieved_chunks = response.get("retrieved_chunks", [])
#     only_chunks = [chunk_info.get("chunk") for chunk_info in retrieved_chunks if chunk_info.get("chunk")]
#     # augmented_prompt = f"You are a telecommunications expert. Generate a summarized response only using the extracted contexts against the prompt '''{prompt}'''."
#     chunks = "'"
#     for chunk in only_chunks:
#         chunks += chunk
#         chunks += "\n"
#     chunks += "'"
#     augmented_prompt = template1.format(context=chunks, query=prompt)
#     return augmented_prompt,chunks

#############my code#########
# global queries
# def generate_augmented_prompt(prompt, response):
#     response = response.json()
#     retrieved_chunks = response.get("retrieved_chunks", [])
#     count=0
#     list_of_5_chunk = []
#     list_of_response = []
#     for chunk_info in retrieved_chunks:
        
#         if chunk_info.get("chunk"):
#             chunk = chunk_info.get("chunk")
#             count=count+1
#             list_of_5_chunk.append(chunk)
#         if count==5:
#             count=0
#             result = "".join(str(item) for item in list_of_5_chunk)
#             template11 = template11.format(context = result,query = queries)
#             cnsapiresponse = get_response_from_llama3(
#                 finalPrompt=template11, 
#                 model='llama3:8b', 
#                 temperature=0.0, 
#                 seed=42, 
#                 top_k=1
#             )
#             list1 = re.findall(r'\"(.*?)\"', cnsapiresponse)
#             list_of_response.append(list1)
#             list_of_5_chunk = []

#     if len(list_of_5_chunk):
#         result = "".join(str(item) for item in list_of_5_chunk)
#         template11 = template11.format(context = result,query = queries)
#         cnsapiresponse = get_response_from_llama3(
#             finalPrompt=template11, 
#             model='llama3:8b', 
#             temperature=0.0, 
#             seed=42, 
#             top_k=1
#         )
#         list1 = re.findall(r'\"(.*?)\"', cnsapiresponse)
#         list_of_response.append(list1)
#         list_of_5_chunk = []
    
#     templateb=templateb.format(context =list_of_response, query= queries)
    

#     only_chunks = [chunk_info.get("chunk") for chunk_info in retrieved_chunks if chunk_info.get("chunk")]
    
#     # augmented_prompt = f"You are a telecommunications expert. Generate a summarized response only using the extracted contexts against the prompt '''{prompt}'''."
#     chunks = "'"
#     for chunk in only_chunks:
#         chunks += chunk
#         chunks += "\n"
#     chunks += "'"
#     # augmented_prompt = template1.format(context=chunks, query=prompt)
#     return templateb,chunks

################ct code #######
import re

global queries

def generate_augmented_prompt(prompt, response):
    response = response.json()
    retrieved_chunks = response.get("retrieved_chunks", [])
    
    list_of_5_chunk = []
    list_of_response = []
    count = 0
    # # print("retrieved_chunks are ", retrieved_chunks)
    # for chunk_info in retrieved_chunks:
    #     chunk = chunk_info.get("chunk")
    #     if chunk:
    #         # list_of_5_chunk.append(chunk)
    #         list_of_5_chunk.append(f"{{{chunk}}}\n")
    #         count += 1
            
    #         # Process every 5 chunks
    #         if count == 5:
    #             count = 0
    #             # result = "".join(str(item) for item in list_of_5_chunk)
    #             result = "".join(list_of_5_chunk)
    #             # Format template11 safely
    #             formatted_template11 = template11.format(context=result, query=queries)
    #             # print("formatted_template11 :  ",formatted_template11)
    #             # Call the LLM function
    #             cnsapiresponse = get_response_from_llama3(
    #                 finalPrompt=formatted_template11, 
    #                 model='llama3:8b', 
    #                 temperature=0.0, 
    #                 seed=42, 
    #                 top_k=1
    #             )
    #             print("formatted_template11 for cnsapiresponse :  ",cnsapiresponse)
    #             # Extract responses
    #             extracted_responses = re.findall(r'\"{.*?}\"', cnsapiresponse)
    #             list_of_response.extend(extracted_responses)
                
    #             # Clear the chunk list for the next batch
    #             list_of_5_chunk = []
    
    # # Handle remaining chunks if any
    # if list_of_5_chunk:
    #     result = "".join(str(item) for item in list_of_5_chunk)
        
    #     # Format template11 safely
    #     formatted_template11 = template11.format(context=result, query=queries)
    #     # print("formatted_template11 :  ",formatted_template11)
    #     # Call the LLM function
    #     cnsapiresponse = get_response_from_llama3(
    #         finalPrompt=formatted_template11, 
    #         model='llama3:8b', 
    #         temperature=0.0, 
    #         seed=42, 
    #         top_k=1
    #     )
    #     print("formatted_template11 for cnsapiresponse :  ",cnsapiresponse)
    #     # Extract responses
    #     extracted_responses = re.findall(r'\"{.*?}\"', cnsapiresponse)
    #     list_of_response.extend(extracted_responses)
    
    for chunk_info in retrieved_chunks:
        chunk = chunk_info.get("chunk")
        if chunk:
            list_of_5_chunk.append(f"{{{chunk}}}\n")
            count += 1
            
            # Process every 5 chunks
            if count == 5:
                count = 0
                result = "".join(list_of_5_chunk)
                formatted_template11 = template11.format(context=result, query=queries)
                
                # Call the LLM function
                cnsapiresponse = get_response_from_llama3(
                    finalPrompt=formatted_template11, 
                    model='llama3:8b', 
                    temperature=0.0, 
                    seed=41, 
                    top_k=1
                )
                print("formatted_template11 for cnsapiresponse:", cnsapiresponse)
                
                # Adjusted regex to extract content within curly braces only
                extracted_responses = re.findall(r'\{.*?\}', cnsapiresponse)
                list_of_response.extend(extracted_responses)
                
                # Clear the chunk list for the next batch
                list_of_5_chunk = []

    # Handle any remaining chunks
    if list_of_5_chunk:
        result = "".join(list_of_5_chunk)
        formatted_template11 = template11.format(context=result, query=queries)
        
        # Call the LLM function
        cnsapiresponse = get_response_from_llama3(
            finalPrompt=formatted_template11, 
            model='llama3:8b', 
            temperature=0.0, 
            seed=41, 
            top_k=5
        )
        print("formatted_template11 for remaining cnsapiresponse:", cnsapiresponse)
        
        # Extract responses with updated regex
        extracted_responses = re.findall(r'\{.*?\}', cnsapiresponse)
        list_of_response.extend(extracted_responses)



    # Format the final templateb with collected responses
    print("list_of_response is ",list_of_response)
    formatted_templateb = templateb.format(context=list_of_response, query=queries)
    
    # Collect only the chunks for the summary
    only_chunks = [chunk_info.get("chunk") for chunk_info in retrieved_chunks if chunk_info.get("chunk")]
    chunks = "\n".join(only_chunks)
    print("final formatted_templateb ", formatted_templateb)
    return formatted_templateb, chunks



# Store LLM generated responses
if "messages" not in st.session_state.keys():
    st.session_state.messages = [{"role": "assistant", "content": "Feel free to question me about networks?"}]
 
# Display or clear chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])
 
def clear_chat_history():
    st.session_state.messages = [{"role": "assistant", "content": "Feel free to question me about networks?"}]
 
# Baisc RAG details 
st.sidebar.title(rag_name)
st.sidebar.markdown(rag_ui_sidebar_content)
st.sidebar.markdown(kbase)
st.sidebar.markdown(chunk_method)
st.sidebar.markdown(chunk_version)
st.sidebar.markdown(metric)
st.sidebar.markdown(index_type)
st.sidebar.markdown(ranker)
st.sidebar.markdown(embedder_used)
st.sidebar.button('Clear Chat History', on_click=clear_chat_history)

# User-provided prompt
if prompt := st.chat_input(disabled=not True):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)

print(prompt)

cnsapiresponse=""
augmented_prompt=""

if prompt:
    template = template.format(query=prompt)
    cnsapiresponse = get_response_from_llama3(finalPrompt=template, model='llama3:8b',temperature = 0.0,seed= 41,top_k = 1)
    print("cnsapiresponse", cnsapiresponse)
    list1 = re.findall(r'\{(.*?)\}', cnsapiresponse)
    str1 = ""
    for i, question in enumerate(list1, 1):
        str1 = str1+f"# {i}. {question}"
    global queries
    queries = str1
    longest_query = max(list1, key=len)
    prompt = longest_query
    print("longest query ", prompt)
    

if prompt:
    print("User Query")
    with tracer.start_as_current_span("User Query") as user_query:
        user_query.set_attribute(
            SpanAttributes.OPENINFERENCE_SPAN_KIND, OpenInferenceSpanKindValues.CHAIN.value
        )
        user_query.set_attribute(SpanAttributes.INPUT_VALUE, prompt)
        
        print("Prompt Augmentation")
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
                augmented_prompt,context = generate_augmented_prompt(prompt, fetched_chunks)
                generating_augmented_prompt.set_attribute("Augmented Prompt", f"{augmented_prompt}")
                # print(augmented_prompt)

        print("LLM Response")
        with tracer.start_as_current_span("LLM Response") as llm_response:
            llm_response.set_attribute(
                SpanAttributes.OPENINFERENCE_SPAN_KIND, OpenInferenceSpanKindValues.CHAIN.value
            )
            # call to CNS LLM API for summarization
            print("calling LLM API for summarization")
            cnsapiresponse = get_response_from_llama3(finalPrompt=augmented_prompt, model='llama3:8b')
            user_query.set_attribute(SpanAttributes.OUTPUT_VALUE, cnsapiresponse)
            print("LLM API call ends, printing the response")
            print(cnsapiresponse)
            print("printing LLM API Response Done")
            llm_response.set_attribute("LLM Response", f"{cnsapiresponse}")

        print("Eval Part")
        # if ground_truth:
        #     with tracer.start_as_current_span("Eval Part") as eval_part:
        #         eval_part.set_attribute(
        #             SpanAttributes.OPENINFERENCE_SPAN_KIND, OpenInferenceSpanKindValues.CHAIN.value
        #         )
        #         eval_part.set_attribute("Ground Truth", f"{ground_truth}")

    # send_metrics(rag_ID, prompt, cnsapiresponse, context, ground_truth,question_type='Metric Evalution',question_category="dedective",source="NR_guidelines") 
def streaming(response):
    for val in response:
        yield val
        time.sleep(0.004)

if st.session_state.messages[-1]["role"] != "assistant":
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            st.write_stream(streaming(cnsapiresponse))
            st.session_state.messages.append({"role": "assistant", "content": cnsapiresponse}) 

        # if ground_truth:
        #     send_metrics(rag_ID, prompt, cnsapiresponse, context, ground_truth) 
        # else:
        #     send_metrics(rag_ID, prompt, cnsapiresponse, context) 
