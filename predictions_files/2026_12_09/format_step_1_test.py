import pandas as pd
import os as os
import numpy as np

kinases_dataset_path="/home/schen123/projects/rrg-guanuofa/schen123/kinases/2026_12_09_kinases_dataset"

subdirs=["step_1_non_kinases_preprocessed"]
save_path="/home/schen123/projects/rrg-guanuofa/schen123/kinases/predictions/predictions_dataset"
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
  
  test_df[["seq_id","seq"]].to_csv(os.path.join(save_path,f"step_{i+1}/step_1_non_kinases_preprocessed_test.csv"),index=False)
  
  print()
