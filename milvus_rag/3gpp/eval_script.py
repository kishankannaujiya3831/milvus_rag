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
# /home/EKRAUMJ/milvus_rag/query_expend.py
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
# from query_expend import prompt_fun
from cns_llm_api import get_response_from_llama3, get_rewritten_query
from utils import rag_name
from utils import find_chunks, isEvalQuestion
from utils import rag_ui_sidebar_content, kbase, chunk_method, metric, index_type, ranker, embedder_used, rag_ID,chunk_version,llm_model
from prompt_template import template1,template4

from routing import routing
from sendMetrics import send_metrics
import pandas as pd
import requests
# from cns_llm_api import get_response_from_llama3, 
# print("hello")
rag_name = "3gpp_synthetic_routing"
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

def get_chunks_df(response):
    response = response.json()
    retrieved_chunks = response.get("retrieved_chunks", [])
    return pd.json_normalize(retrieved_chunks)

def generate_augmented_prompt(prompt, response,prompt_template):
    response = response.json()
    retrieved_chunks = response.get("retrieved_chunks", [])
    only_chunks = [chunk_info.get("chunk") for chunk_info in retrieved_chunks if chunk_info.get("chunk")]
    # augmented_prompt = f"You are a telecommunications expert. Generate a summarized response only using the extracted contexts against the prompt '''{prompt}'''."
    chunks = "'"
    for chunk in only_chunks:
        chunks += chunk
        chunks += "\n"
    chunks += "'"
    augmented_prompt = prompt_template.format(context=chunks, query=prompt)
    return augmented_prompt,chunks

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
st.sidebar.markdown(llm_model)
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

# print(prompt)

cnsapiresponse=""
augmented_prompt=""


import pandas as pd
# question_file = r"/home/EKRAUMJ/milvus_rag/data/3gpp.csv"
# data = pd.read_csv(question_file)

question_file = r"/home/EKRAUMJ/milvus_rag/3gpp/SyntheticQnA.xlsx"
data = pd.read_excel(question_file)
data.columns = data.columns.str.strip()
count=0
results = []
for index, row in data.iterrows():
    prompt = row['Question']
    ground_truth = row['LLM Answer(Ground Truth)']
    classification = row['Category']
    print("count ",count)
    count=count+1
    df=pd.read_excel("/home/EKRAUMJ/milvus_rag/data/prompt_routing.xlsx")
    
    prompt_template,hyperparameter_dict,v_cla,query_classifications = routing(prompt,df)
    
    # v_cla,result = prompt_fun(prompt)
    temp = 0.0
    top_p = 0.0
    top_k = 1
    frequency_penalty = 0
    presence_penalty = 0.0

    if "temperature" in hyperparameter_dict:
        temp =  hyperparameter_dict.get('temperature')
    if "top_k" in hyperparameter_dict:
        top_k =  hyperparameter_dict.get('top_k')
    
    
    with tracer.start_as_current_span("User Query") as user_query:
        user_query.set_attribute(
            SpanAttributes.OPENINFERENCE_SPAN_KIND, OpenInferenceSpanKindValues.CHAIN.value
        )
        user_query.set_attribute(SpanAttributes.INPUT_VALUE, prompt)
        user_query.set_attribute(SpanAttributes.LLM_MODEL_NAME, llm_model)

        # print("Prompt Augmentation")
        with tracer.start_as_current_span("Prompt Augmentation") as prompt_augmentation:
            prompt_augmentation.set_attribute(
                SpanAttributes.OPENINFERENCE_SPAN_KIND, OpenInferenceSpanKindValues.CHAIN.value
            )

            with tracer.start_as_current_span("Fetch Chunks") as fetch_chunks:
                fetch_chunks.set_attribute(
                    SpanAttributes.OPENINFERENCE_SPAN_KIND, OpenInferenceSpanKindValues.CHAIN.value
                )
                fetched_chunks = find_chunks(prompt)


                # chunk_score_map = extract_chunks(fetched_chunks)
                # get_chunks_df()
                # fetch_chunks.set_attribute(f"total_chunks", f"{len(chunk_score_map)}")

                # for i, (chunk, score) in enumerate(chunk_score_map.items()):
                #     fetch_chunks.set_attribute(f"Chunk Score {i+1}", f"{score}")
                #     fetch_chunks.set_attribute(f"Chunk Content {i+1}", f"{chunk}")

                
                chunks_df = get_chunks_df(fetched_chunks)
                fetch_chunks.set_attribute(f"total_chunks", f"{len(chunks_df)}")
                for i, row in chunks_df.iterrows(): 
                    fetch_chunks.set_attribute(f"chunk_#_0{i+1}.text", f"{row['chunk']}")
                    fetch_chunks.set_attribute(f"chunk_#_0{i+1}.score", f"{row['score']}")
                    fetch_chunks.set_attribute(f"chunk_#_0{i+1}.metadata.chunk_id", f"{row['metadata.chunk_id']}")
                    fetch_chunks.set_attribute(f"chunk_#_0{i+1}.metadata.source_document", f"{row['metadata.source_document']}")



            with tracer.start_as_current_span("Generating Augmented Prompt") as generating_augmented_prompt:
                generating_augmented_prompt.set_attribute(
                    SpanAttributes.OPENINFERENCE_SPAN_KIND, OpenInferenceSpanKindValues.CHAIN.value
                )
                result = prompt
                # print("combined results are ",result)
                augmented_prompt,context = generate_augmented_prompt(result, fetched_chunks,prompt_template)
                generating_augmented_prompt.set_attribute("Augmented Prompt", f"{augmented_prompt}")
                # print(augmented_prompt)

        # print("LLM Response")
        with tracer.start_as_current_span("LLM Response") as llm_response:
            llm_response.set_attribute(
                SpanAttributes.OPENINFERENCE_SPAN_KIND, OpenInferenceSpanKindValues.CHAIN.value
            )
            # call to CNS LLM API for summarization
            # print("calling LLM API for summarization")
            cnsapiresponse = get_response_from_llama3(finalPrompt=augmented_prompt, model=llm_model,temperature=temp,top_k=top_k)
            user_query.set_attribute(SpanAttributes.OUTPUT_VALUE, cnsapiresponse)
            results.append(cnsapiresponse)
            # print("LLM API call ends, printing the response") 
            # print(cnsapiresponse)
            
            # print("printing LLM API Response Done")
            llm_response.set_attribute("LLM Response", f"{cnsapiresponse}")
        
        # print("Eval Part")
        # if ground_truth:
        #     with tracer.start_as_current_span("Eval Part") as eval_part:
        #         eval_part.set_attribute(
        #             SpanAttributes.OPENINFERENCE_SPAN_KIND, OpenInferenceSpanKindValues.CHAIN.value
        #         )
        #         eval_part.set_attribute("Ground Truth", f"{ground_truth}")
        #         eval_part.set_attribute("Query Classification",f"{v_cla}")
        #         eval_part.set_attribute("Query Intention",f"{query_classifications}")
    # send_metrics(rag_ID, prompt, cnsapiresponse, context, ground_truth,question_type='Metric Evalution',question_category=classification,source="3gpp") 

data['answer']=results
data.to_csv("routing.csv")
# df=pd.DataFrame(results)
# df.to_csv("3gpp_output_routing.csv")


def streaming(response):
    for val in response:
        yield val
        time.sleep(0.004)

if st.session_state.messages[-1]["role"] != "assistant":
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            st.write_stream(streaming(cnsapiresponse))
            st.session_state.messages.append({"role": "assistant", "content": cnsapiresponse}) 

    # send_metrics(rag_ID, prompt, cnsapiresponse, context) 
