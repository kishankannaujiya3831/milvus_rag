#!/bin/bash
 
# Activate the virtual environment
source /home/EKRAUMJ/local_llm/myEnv/bin/activate

# Deploy
nohup python -u /home/EKRAUMJ/milvus_rag/3gpp/eval_script.py > /home/EKRAUMJ/milvus_rag/3gpp/eval_script.log 2>&1 &
