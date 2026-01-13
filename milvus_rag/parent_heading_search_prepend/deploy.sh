#!/bin/bash
 
# Activate the virtual environment
source /home/EKRAUMJ/local_llm/myEnv/bin/activate

# Deploy
nohup streamlit run /home/EKRAUMJ/milvus_rag/parent_heading_search_prepend/densevector_search_append.py --server.port=8543 > /home/EKRAUMJ/milvus_rag/parent_heading_search_prepend/densevector_search_prepend.log 2>&1 &
