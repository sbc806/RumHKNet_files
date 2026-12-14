import os as os
import pandas as pd
import numpy as np

fasta_path="/home/schen123/projects/rrg-guanuofa/schen123/kinases/2026_12_09_kinases_dataset/fasta"

steps=["step_1_non_kinases_preprocessed","extra_p_2_class_v3_kinases_only","step_3_11_family","extra_p_133_class_v3_batch"]

for i, each_step in enumerate(steps):
  step_results=pd.read_csv(os.path.join(fasta_path,f"{each_step}/step_{i+1}_results.tsv"),sep="\t")
  print(len(step_results),step_results.columns)
  query_unique=np.unique(step_results["query"])
  print(len(query_unique))
  
  step_results_unique={}
  """
  for i in range(0,len(step_results)):
    step_results_unique[f"step_{i+1}"]={}
    query=step_results["query"].iloc[i]
    fident=step_results["fident"].iloc[i]
    if query not in step_results_unique:
      step_results_unique[f"step_{i+1}"][query]=i
    else:
      current_fident=step_results.iloc[step_results_unique[query]]["fident"]
      if fident>current_fident:
        step_results_unique[f"step_{i+1}"][query]=i
  """
  """
  for i,query in enumerate(query_unique):
    step_results_query=step_results[step_results["query"]==query]
    max_fident=np.argmax(step_results_query["fident"])
    # print(max_fident)
    step_results_unique[query]=list(step_results_query.iloc[max_fident].values)
    """
  top_hits = (
    step_results.sort_values('fident', ascending=False)
      .drop_duplicates(subset='query', keep='first'))
  step_results_unique[f"step_{i+1}"]=top_hits
  
for step in step_results_unique:
  print(step,len(step_results_unique[step]))
  step_results_unique[step].to_csv(f"/home/schen123/projects/rrg-guanuofa/schen123/kinases/2026_12_09_kinases_dataset/mmseqs2_results/{step}_results_unique.tsv",sep="\t",index=False)
