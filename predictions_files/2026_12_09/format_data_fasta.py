import pandas as pd
import os as os
import numpy as np

kinases_dataset_path="/home/schen123/projects/rrg-guanuofa/schen123/kinases/2026_12_09_kinases_dataset"

subdirs=["step_1_non_kinases_preprocessed","extra_p_2_class_v3_kinases_only","step_3_11_family","extra_p_133_class_v3_batch"]
# save_path="/home/schen123/projects/rrg-guanuofa/schen123/kinases/predictions/predictions_dataset"
for i,subdir in enumerate(subdirs):
  dir_path=os.path.join(kinases_dataset_path,subdir)
  if i<=1:
    additional_dirs="protein/binary_class"
  else:
    additional_dirs="protein/multi_class"
    
  train_df=pd.read_csv(os.path.join(dir_path,f"{additional_dirs}/train/train.csv"))

  test_df=pd.read_csv(os.path.join(dir_path,f"{additional_dirs}/test/test.csv"))
  print(i,subdir,len(train_df),len(test_df))
  print(train_df.columns)
  print(test_df.columns)
  
  train_test_df=pd.concat([train_df,test_df],axis=0)
  print(len(train_df)+len(test_df),len(train_test_df),train_test_df.columns)

  with open(os.path.join(kinases_dataset_path,f"fasta/{subdir}/train/train.fasta"),"w") as f:
    for j in range(0,len(train_df)):
      seq_id=train_df["seq_id"].iloc[j]
      seq=train_df["seq"].iloc[j]
      f.write(f">{seq_id}\n")
      f.write(f"{seq}\n")

  with open(os.path.join(kinases_dataset_path,f"fasta/{subdir}/test/test.fasta"),"w") as f:
    for j in range(0,len(test_df)):
      seq_id=test_df.iloc["seq_id"].iloc[j]
      seq=test_df["seq"].iloc[j]
      f.write(f">{seq_id}\n")
      f.write(f"{seq}\n")
      
  
  print()
