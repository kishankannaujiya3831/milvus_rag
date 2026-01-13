#!/bin/bash
 
# Activate the virtual environment
source /home/EKRAUMJ/local_llm/myEnv/bin/activate

# Deploy
nohup streamlit run /home/EKRAUMJ/milvus_rag/densevector_search_prepend/densevector_search_append.py --server.port=8542 > /home/EKRAUMJ/milvus_rag/densevector_search_prepend/densevector_search_prepend.log 2>&1 &
