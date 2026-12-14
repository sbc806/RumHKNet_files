import os as os
import pandas as pd
import numpy as np
from sklearn.metrics import accuracy_score,f1_score
fasta_path="/home/schen123/projects/rrg-guanuofa/schen123/kinases/2026_12_09_kinases_dataset/fasta"

steps=["step_1_non_kinases_preprocessed","extra_p_2_class_v3_kinases_only","step_3_11_family","extra_p_133_class_v3_batch"]
step_results_unique={}
"""
for i, each_step in enumerate(steps):
  step_results=pd.read_csv(os.path.join(fasta_path,f"{each_step}/step_{i+1}_results.tsv"),sep="\t")
  print(len(step_results),step_results.columns)
  query_unique=np.unique(step_results["query"])
  print(len(query_unique))
  
  top_hits = (
    step_results.sort_values('fident', ascending=False)
      .drop_duplicates(subset='query', keep='first'))
  step_results_unique[f"step_{i+1}"]=top_hits
  
for step in step_results_unique:
  print(step,len(step_results_unique[step]))
  step_results_unique[step].to_csv(f"/home/schen123/projects/rrg-guanuofa/schen123/kinases/2026_12_09_kinases_dataset/mmseqs2_results/{step}_results_unique.tsv",sep="\t",index=False)
"""

steps=["step_1","step_2","step_3","step_4"]
for each_step in steps:
  print(each_step)
  train=pd.read_csv(f"/home/schen123/projects/rrg-guanuofa/schen123/kinases/2026_12_09_kinases_dataset/predictions/{each_step}/train_predictions.csv")
  test=pd.read_csv(f"/home/schen123/projects/rrg-guanuofa/schen123/kinases/2026_12_09_kinases_dataset/predictions/{each_step}/test_predictions.csv")
  mmseqs2_results=pd.read_csv(f"/home/schen123/projects/rrg-guanuofa/schen123/kinases/2026_12_09_kinases_dataset/mmseqs2_results/{each_step}_results_unique.tsv",sep="\t")

  train.index=train["seq_id"].values
  test.index=test["seq_id"].values
  mmseqs2_results.index=mmseqs2_results["query"].values
  """
  print()
  train_acc=accuracy_score(train["label"],train["pred"])
  test_acc=accuracy_score(test["label"],test["pred"])
  if each_step=="step_1" or each_step=="step_2":
    train_f1=f1_score(train["label"],train["pred"])
    test_f1=f1_score(test["label"],test["pred"])
  else:
    train_f1=f1_score(train["label"],train["pred"],average="macro")
    test_f1=f1_score(test["label"],test["pred"],average="macro")
  print("Train Accuracy",train_acc,"Train F1 Score:",train_f1)
  print("Test Accuracy:",test_acc,"Test F1 Score:",test_f1)
  print()
   """

  print()
  test_not_mmseqs=test[~test.index.isin(mmseqs2_results.index)]
  print("Number of test sequences not kept:",len(test_not_mmseqs))
  acc=accuracy_score(test_not_mmseqs["label"],test_not_mmseqs["pred"])
  if each_step=="step_1" or each_step=="step_2":
    f1=f1_score(test_not_mmseqs["label"],test_not_mmseqs["pred"])
  else:
    f1=f1_score(test_not_mmseqs["label"],test_not_mmseqs["pred"],average="macro")
  print("Accuracy:",round(acc,4),"F1 Score:",round(f1,4))
  print()
  
  # print(len(train),len(test),len(mmseqs2_results),np.unique(mmseqs2_results["query"]).shape)
  print("Number of test sequences:",len(test),"Number of test sequences kept with -c 0.8 --cov-mode 0:",len(mmseqs2_results))
  filter_1=mmseqs2_results["fident"]<0.3
  filter_2=(mmseqs2_results["fident"]>=0.3)&(mmseqs2_results["fident"]<0.5)
  filter_3=(mmseqs2_results["fident"]>=0.5)&(mmseqs2_results["fident"]<0.7)
  filter_4=(mmseqs2_results["fident"]>=0.7)&(mmseqs2_results["fident"]<0.9)
  filter_5=mmseqs2_results["fident"]>=0.9
  print(np.sum(filter_1)+np.sum(filter_2)+np.sum(filter_3)+np.sum(filter_4)+np.sum(filter_5))
  filters={"<0.3":filter_1,">=0.3 and <0.5":filter_2,">=0.5 and <0.7":filter_3,">=0.7 and <0.9":filter_4,">=0.9":filter_5}
  for filter in filters:
    print(filter,np.sum(filters[filter]))
    selected_seq_id=mmseqs2_results[filters[filter]].index
    y_true=test.loc[selected_seq_id]["label"]
    y_pred=test.loc[selected_seq_id]["pred"]
    acc=accuracy_score(y_true,y_pred)
    if each_step=="step_1" or each_step=="step_2":
      f1=f1_score(y_true,y_pred)
    else:
      f1=f1_score(y_true,y_pred,average='macro')
    print("Accuracy:",round(acc,4),"F1 Score:",round(f1,4))
  print()
