#!/bin/bash
 
# Activate the virtual environment
source /home/EKRAUMJ/local_llm/myEnv/bin/activate

# Deploy
nohup streamlit run /home/EKRAUMJ/milvus_rag/3gpp/dense_routing.py --server.port=8562 > /home/EKRAUMJ/milvus_rag/3gpp/dense_routing.log 2>&1 &
