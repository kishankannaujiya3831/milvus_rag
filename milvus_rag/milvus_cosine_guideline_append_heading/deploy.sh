#!/bin/bash
 
# Activate the virtual environment
source /home/EKRAUMJ/local_llm/myEnv/bin/activate

# Deploy
nohup streamlit run /home/EKRAUMJ/milvus_rag/milvus_cosine_guideline_append_heading/milvus_hybrid_guideline_append_doc.py --server.port=8540 > /home/EKRAUMJ/milvus_rag/milvus_cosine_guideline_append_heading/milvus_hybrid_guideline_append_doc.log 2>&1 &
 