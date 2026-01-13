#!/bin/bash
 
# Activate the virtual environment
source /home/EKRAUMJ/local_llm/myEnv/bin/activate

# Deploy
nohup streamlit run /home/EKRAUMJ/milvus_rag/parent_heading_rerouting_append_v5/parent_heading_rerouting_append_v5.py --server.port=8547 > /home/EKRAUMJ/milvus_rag/parent_heading_rerouting_append_v5/parent_heading_rerouting_append_v5.log 2>&1 &
