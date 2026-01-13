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
import pandas as pd
import json

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from cns_llm_api import get_response_from_llama3
from utils import (
    rag_ui_sidebar_content,
    find_chunks,
    rag_name,
    isEvalQuestion,
    kbase,
    chunk_method,
    metric,
    index_type,
    ranker,
    embedder_used,
    rag_ID,
    chunk_version,
    llm_model,
)
from prompt_template import template1, template4
from routing import routing

def extract_chunks(response):
    try:
        response = response.json()
        chunk_score_map = {
            chunk_info.get("chunk"): chunk_info.get("score")
            for chunk_info in response.get("retrieved_chunks", [])
            if chunk_info.get("chunk") and chunk_info.get("score") is not None
        }
        return chunk_score_map
    except Exception as e:
        print("Error extracting chunks:", e)
        return {}

def generate_augmented_prompt(prompt, response, prompt_template):
    try:
        response = response.json()
        retrieved_chunks = [
            chunk_info.get("chunk") for chunk_info in response.get("retrieved_chunks", []) if chunk_info.get("chunk")
        ]
        context = "\n".join(retrieved_chunks)
        augmented_prompt = prompt_template.format(context=context, query=prompt)
        return augmented_prompt, context
    except Exception as e:
        print("Error generating augmented prompt:", e)
        return "", ""

# File paths
question_file = r"/home/EKRAUMJ/milvus_rag/data/qna_version5.csv"
output_file = r"/home/EKRAUMJ/milvus_rag/data/qna_with_responses.csv"
prompt_routing_file = r"/home/EKRAUMJ/milvus_rag/data/prompt_routing.xlsx"

# Read input files
try:
    data = pd.read_csv(question_file, encoding='ISO-8859-1')
    data.columns = data.columns.str.strip()
    df = pd.read_excel(prompt_routing_file)
except Exception as e:
    print("Error reading input files:", e)
    sys.exit(1)

data['rag_response'] = None
data['Classifier'] = None
count=0
for index, row in data.iterrows():
    try:
        # count=count+1
        # if count==15:
        #     break
        prompt = row['question']
        prompt_template, hyperparameter_dict, v_cla = routing(prompt, df)

        print(f"Row {index + 1}: Prompt: {prompt}")
        print(f"Template: {prompt_template}")
        print(f"Hyperparameters: {hyperparameter_dict}")
        print(f"Classifier: {v_cla}")

        # if v_cla == "Direct":
        temp = hyperparameter_dict.get('temperature', 0.0)
        top_k = hyperparameter_dict.get('top_k', 1)

        fetched_chunks = find_chunks(prompt)
        chunk_score_map = extract_chunks(fetched_chunks)
        augmented_prompt, context = generate_augmented_prompt(prompt, fetched_chunks, prompt_template)

        cnsapiresponse = get_response_from_llama3(
            finalPrompt=augmented_prompt,
            model=llm_model,
            temperature=temp,
            top_k=top_k
        )
        data.at[index, 'rag_response'] = cnsapiresponse
        data.at[index, 'Classifier'] = v_cla
        # else:
        #     print(f"Skipping row {index + 1}, Classifier is not 'Direct'.")
        #     data.at[index, 'Classifier'] = v_cla
    except Exception as e:
        print(f"Error processing row {index + 1}: {e}")
    finally:
        print(f"Processed row {index + 1}/{len(data)}")


# Save results
try:
    data.to_csv(output_file, index=False)
    print(f"Processed data saved to {output_file}")
except Exception as e:
    print("Error saving output:", e)
