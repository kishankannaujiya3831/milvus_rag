import os
import sys
from openinference.semconv.resource import ResourceAttributes
from opentelemetry import trace
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor
from openinference.semconv.trace import OpenInferenceSpanKindValues, SpanAttributes

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from cns_llm_api import get_response_from_llama3

from question_ground_truth_map import getQuestionGroundTruthMap_v5
from prompt_template import template1, template4
from sendMetrics import send_metrics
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
    llm_model
)
from routing import routing
import pandas as pd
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
# def extract_chunks(response):
#     response = response.json()
#     chunk_score_map = {}
#     retrieved_chunks = response.get("retrieved_chunks", [])
#     for chunk_info in retrieved_chunks:
#         chunk_content = chunk_info.get("chunk")
#         score = chunk_info.get("score")
#         if chunk_content and score:
#             chunk_score_map[chunk_content] = score
#     return chunk_score_map

def get_chunks_df(response):
    response = response.json()
    retrieved_chunks = response.get("retrieved_chunks", [])
    return pd.json_normalize(retrieved_chunks)


def generate_augmented_prompt(prompt, response,prompt_template):
    response = response.json()
    retrieved_chunks = response.get("retrieved_chunks", [])
    only_chunks = [chunk_info.get("chunk") for chunk_info in retrieved_chunks if chunk_info.get("chunk")]
    chunks = "'"
    for chunk in only_chunks:
        chunks += chunk
        chunks += "\n"
    chunks += "'"
    augmented_prompt = prompt_template.format(context=chunks, query=prompt)
    return augmented_prompt,chunks

question_ground_truth_map = getQuestionGroundTruthMap_v5()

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


for index, row in question_ground_truth_map.iterrows():
    # print("\n\n",prompt)
    print("row are ",row)
    cnsapiresponse=""
    augmented_prompt=""
    prompt = row['question']
    ground_truth = row['ground_truth']
    classification = row['classification']

    prompt_template, hyperparameter_dict, v_cla = routing(prompt, df)

    print(f"Row {index + 1}: Prompt: {prompt}")
    print(f"Template: {prompt_template}")
    print(f"Hyperparameters: {hyperparameter_dict}")
    print(f"Classifier: {v_cla}")

    temp = hyperparameter_dict.get('temperature', 0.0)
    top_k = hyperparameter_dict.get('top_k', 1)
    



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
                # chunk_score_map = extract_chunks(fetched_chunks)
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
                augmented_prompt,context = generate_augmented_prompt(prompt, fetched_chunks,prompt_template)
                generating_augmented_prompt.set_attribute("Augmented Prompt", f"{augmented_prompt}")
                # print(augmented_prompt)

        print("LLM Response")
        with tracer.start_as_current_span("LLM Response") as llm_response:
            llm_response.set_attribute(
                SpanAttributes.OPENINFERENCE_SPAN_KIND, OpenInferenceSpanKindValues.CHAIN.value
            )
            # call to CNS LLM API for summarization
            print("calling LLM API for summarization")
            cnsapiresponse = get_response_from_llama3(finalPrompt=augmented_prompt, model=llm_model,temperature=temp,top_k=top_k)
            user_query.set_attribute(SpanAttributes.OUTPUT_VALUE, cnsapiresponse)
            print("LLM API call ends, printing the response")
            print(cnsapiresponse)
            print("printing LLM API Response Done")
            llm_response.set_attribute("LLM Response", f"{cnsapiresponse}")
        
        print("Eval Part")
        if ground_truth:
            with tracer.start_as_current_span("Eval Part") as eval_part:
                eval_part.set_attribute(
                    SpanAttributes.OPENINFERENCE_SPAN_KIND, OpenInferenceSpanKindValues.CHAIN.value
                )
                eval_part.set_attribute("Ground Truth", f"{ground_truth}")

    send_metrics(rag_ID, prompt, cnsapiresponse, context, ground_truth,question_type='Metric Evalution',question_category=classification,source="NR_guidelines") 
    