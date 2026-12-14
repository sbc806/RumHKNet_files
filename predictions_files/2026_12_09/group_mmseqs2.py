import os as os
import pandas as pd
import numpy as np

fasta_path="/home/schen123/projects/rrg-guanuofa/schen123/kinases/2026_12_09_kinases_dataset/fasta"

steps=["step_1_non_kinases_preprocessed","extra_p_2_class_v3_kinases_family","step_3_11_family","extra_p_133_class_v3_batch"]

for i, each_step in enumerate(steps):
  step_results=pd.read_csv(os.path.join(fasta_path,f"{each_step}/step_{i+1}_results.tsv"),sep="\t")
  print(len(step_results),step_results.columns)
  
