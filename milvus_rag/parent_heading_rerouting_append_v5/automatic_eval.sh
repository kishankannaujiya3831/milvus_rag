#!/bin/bash
 
# Activate the virtual environment
source /home/EKRAUMJ/local_llm/myEnv/bin/activate

# Deploy
nohup python -u /home/EKRAUMJ/milvus_rag/parent_heading_rerouting_append_v5/eval_script.py > /home/EKRAUMJ/milvus_rag/parent_heading_rerouting_append_v5/eval_script.log 2>&1 &
 
