import pandas as pd
import os as os
import numpy as np

kinases_dataset_path="/home/schen123/projects/rrg-guanuofa/schen123/kinases/2026_12_09_kinases_dataset"

subdirs=["step_1_non_kinases_preprocessed","extra_p_2_class_v3_kinases_only","step_3_11_family","extra_p_133_class_v3_batch"]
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
  
  train_test_df=pd.concat([train_df,test_df],axis=0)
  print(len(train_df)+len(test_df),len(train_test_df),train_test_df.columns)

  train_test_df_small=train_test_df[train_test_df["seq"].str.len()<=1500]
  train_test_df_large=train_test_df[train_test_df["seq"].str.len()>1500]

  print(len(train_test_df_small),len(train_test_df_large),len(train_test_df_small)+len(train_test_df_large))

  if i<=1:
    end_num=1200000
    # train_test_df_small[:end_num][["seq_id","seq"]].to_csv(os.path.join(save_path,f"step_{i+1}/2026_12_09_train_test_small_0.csv"),index=False)
    # train_test_df_small[end_num:][["seq_id","seq"]].to_csv(os.path.join(save_path,f"step_{i+1}/2026_12_09_train_test_small_1.csv"),index=False)
    # print(len(test_df))
    # test_df[["seq_id","seq"]].to_csv(os.path.join(save_path,f"step_{i+1}/2026_12_09_test.csv"),index=False)
  elif i==3:
    print(subdir)
    # train_test_df_small[["seq_id","seq"]].to_csv(os.path.join(save_path,f"step_{i+1}/2026_12_09_train_test_small_0.csv"),index=False)
    print(len(train_df),len(test_df))
    num_each=200000
    train_df[:num_each][["seq_id","seq","batch"]].to_csv(os.path.join(save_path,f"step_{i+1}/2026_12_09_train_0.csv"),index=False)
    train_df[num_each:num_each*2][["seq_id","seq","batch"]].to_csv(os.path.join(save_path,f"step_{i+1}/2026_12_09_train_1.csv"),index=False)
    train_df[num_each*2:][["seq_id","seq","batch"]].to_csv(os.path.join(save_path,f"step_{i+1}/2026_12_09_train_2.csv"),index=False)
    test_df[["seq_id","seq","batch"]].to_csv(os.path.join(save_path,f"step_{i+1}/2026_12_09_test.csv"),index=False)
                                                                    
  # train_test_df_large[["seq_id","seq"]].to_csv(os.path.join(save_path,f"step_{i+1}/2026_12_09_train_test_large.csv"),index=False)
  
  print()
