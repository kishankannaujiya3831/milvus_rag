#!/bin/bash
 
# Activate the virtual environment
source /home/EKRAUMJ/local_llm/myEnv/bin/activate

# Deploy
nohup python -u /home/EKRAUMJ/milvus_rag/milvus_parent_append_v6/eval_script.py > /home/EKRAUMJ/milvus_rag/milvus_parent_append_v6/eval_script.log 2>&1 &
 
