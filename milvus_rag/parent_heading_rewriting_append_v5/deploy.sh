#!/bin/bash
 
# Activate the virtual environment
source /home/EKRAUMJ/local_llm/myEnv/bin/activate

# Deploy
nohup streamlit run parent_heading_rewriting_append_v5.py --server.port=8546 > parent_heading_rewriting_append_v5.log 2>&1 &
