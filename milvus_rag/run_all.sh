#!/bin/bash

# Activate the virtual environment
source /home/EKRAUMJ/local_llm/myEnv/bin/activate


Run second script
echo "Running densevector_search_prepend script"
nohup python -u /home/EKRAUMJ/milvus_rag/milvus_dense_append_v6/eval_script.py > /home/EKRAUMJ/milvus_rag/milvus_dense_append_v6/eval_script.log 2>&1 &
pid=$!
wait $pid

Run third script
echo "Running parent_heading_search_append script"
nohup python -u /home/EKRAUMJ/milvus_rag/milvus_mmr_append_v6/eval_script.py > /home/EKRAUMJ/milvus_rag/milvus_mmr_append_v6/eval_script.log 2>&1 &
pid=$!
wait $pid

Run fourth script
echo "Running parent_heading_search_prepend script"
nohup python -u /home/EKRAUMJ/milvus_rag/milvus_parent_append_v6/eval_script.py > /home/EKRAUMJ/milvus_rag/milvus_parent_append_v6/eval_script.log 2>&1 &
pid=$!
wait $pid

# echo "Running parent_heading_search_prepend script"
# nohup python -u /home/EKRAUMJ/milvus_rag/milvus_hybrid_append_v5/eval_script.py > /home/EKRAUMJ/milvus_rag/milvus_hybrid_append_v5/eval_script.log 2>&1 &
# pid=$!
# wait $pid

echo "All scripts have been executed sequentially."

