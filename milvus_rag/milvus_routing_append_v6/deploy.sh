#!/bin/bash
 
# Activate the virtual environment
source /home/EKRAUMJ/local_llm/myEnv/bin/activate

# Deploy
nohup streamlit run /home/EKRAUMJ/milvus_rag/milvus_routing_append_v6/densevector_search_append.py --server.port=8564 > /home/EKRAUMJ/milvus_rag/milvus_routing_append_v6/densevector_search_append.log 2>&1 &
