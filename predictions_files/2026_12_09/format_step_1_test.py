import pandas as pd
import os as os
import numpy as np
from sklearn.metrics import accuracy_score,f1_score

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
  
  # test_df[["seq_id","seq"]].to_csv(os.path.join(save_path,f"step_{i+1}/step_1_non_kinases_preprocessed_test.csv"),index=False)
  
  print()

dataset_path="/home/schen123/projects/rrg-guanuofa/schen123/kinases/predictions/predictions_dataset/step_1"
predictions_path="/home/schen123/projects/rrg-guanuofa/schen123/kinases/predictions/predicted_results/step_1/both"

test_predicted_df=pd.read_csv(os.path.join(predictions_path,"step_1_non_kinases_preprocessed_test_predicted_02_v2.csv"))
print(len(test_df),len(test_predicted_df),test_df.columns,test_predicted_df.columns)
same=test_df["seq_id"]==test_predicted_df["seq_id"]
same_1=test_df["seq"].values==test_predicted_df["seq"].values
print(np.sum(same),np.sum(~same),np.sum(same_1),np.sum(~same_1))

acc=accuracy_score(test_df["label"],test_predicted_df["label"])
f1=f1_score(test_df["label"],test_predicted_df["label"])
print("Accuracy:",acc,"F1 Score:",f1)
