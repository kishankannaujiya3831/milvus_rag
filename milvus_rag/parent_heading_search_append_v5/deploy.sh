#!/bin/bash
 
# Activate the virtual environment
source /home/EKRAUMJ/local_llm/myEnv/bin/activate

# Deploy
nohup streamlit run /home/EKRAUMJ/milvus_rag/parent_heading_search_append_v5/densevector_search_append.py --server.port=8545 > /home/EKRAUMJ/milvus_rag/parent_heading_search_append_v5/densevector_search_append.log 2>&1 &
