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

from cns_llm_api import get_response_from_llama3, get_rewritten_query
from utils import rag_name
from utils import find_chunks, isEvalQuestion
from utils import rag_ui_sidebar_content, kbase, chunk_method, metric, index_type, ranker, embedder_used, rag_ID,chunk_version
from prompt_template import template1



# from cns_llm_api import get_response_from_llama3, 
# print("hello")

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

def generate_augmented_prompt(prompt, response):
    response = response.json()
    retrieved_chunks = response.get("retrieved_chunks", [])
    only_chunks = [chunk_info.get("chunk") for chunk_info in retrieved_chunks if chunk_info.get("chunk")]
    # augmented_prompt = f"You are a telecommunications expert. Generate a summarized response only using the extracted contexts against the prompt '''{prompt}'''."
    chunks = "'"
    for chunk in only_chunks:
        chunks += chunk
        chunks += "\n"
    chunks += "'"
    augmented_prompt = template1.format(context=chunks, query=prompt)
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
    ground_truth = isEvalQuestion(prompt)


if prompt:
    # result = prompt_fun(prompt)
    # prompt = prompt + result
    print("User Query")
    with tracer.start_as_current_span("User Query") as user_query:
        user_query.set_attribute(
            SpanAttributes.OPENINFERENCE_SPAN_KIND, OpenInferenceSpanKindValues.CHAIN.value
        )
        user_query.set_attribute(SpanAttributes.INPUT_VALUE, prompt)
        

        with tracer.start_as_current_span("Query Rewriting") as query_rewriting:
            query_rewriting.set_attribute(
                SpanAttributes.OPENINFERENCE_SPAN_KIND, OpenInferenceSpanKindValues.CHAIN.value
            )

            augemented_prompt_to_rewrite_query, rewritten_query = get_rewritten_query(prompt)
            with tracer.start_as_current_span("Generating Augumented Prompt for query Rewriting") as augumented_prompt_for_query_rewriting:
                augumented_prompt_for_query_rewriting.set_attribute(
                    SpanAttributes.OPENINFERENCE_SPAN_KIND, OpenInferenceSpanKindValues.CHAIN.value
                )
                augumented_prompt_for_query_rewriting.set_attribute("Augumented Prompt for query Rewriting", f"{augemented_prompt_to_rewrite_query}")

            with tracer.start_as_current_span("Rewritten Query")  as query_rewritten:
                query_rewritten.set_attribute(
                    SpanAttributes.OPENINFERENCE_SPAN_KIND, OpenInferenceSpanKindValues.CHAIN.value
                )
                query_rewritten.set_attribute("User Query", f"{prompt}")
                query_rewritten.set_attribute("Rewritten Query", f"{rewritten_query}")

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
