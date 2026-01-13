#!/bin/bash
 
# Activate the virtual environment
source /home/EKRAUMJ/local_llm/myEnv/bin/activate

# Deploy
nohup streamlit run /home/EKRAUMJ/milvus_rag/3gpp/dense.py --server.port=8563 > /home/EKRAUMJ/milvus_rag/3gpp/dense.log 2>&1 &
