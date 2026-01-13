#!/bin/bash
 
# Activate the virtual environment
source /home/EKRAUMJ/local_llm/myEnv/bin/activate

# Deploy
nohup streamlit run /home/EKRAUMJ/milvus_rag/densevector_search_append/densevector_search_append.py --server.port=8541 > /home/EKRAUMJ/milvus_rag/densevector_search_append/densevector_search_append_cosine.log 2>&1 &
