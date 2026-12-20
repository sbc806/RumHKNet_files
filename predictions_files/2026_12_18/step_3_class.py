import pandas as pd
import os as os
import numpy as np
from sklearn.metrics import confusion_matrix,accuracy_score,precision_score,recall_score,f1_score,multilabel_confusion_matrix
import json

train_test_path="/home/schen123/projects/rrg-guanuofa/schen123/kinases/2026_12_09_kinases_dataset"
step_1_train_test_path=os.path.join(train_test_path,"step_1_non_kinases_preprocessed/protein/binary_class")
step_2_train_test_path=os.path.join(train_test_path,"extra_p_2_class_v3_kinases_only/protein/binary_class")
step_3_train_test_path=os.path.join(train_test_path,"step_3_11_family/protein/multi_class")
step_4_train_test_path=os.path.join(train_test_path,"extra_p_133_class_v3_batch/protein/multi_class")
dataset_path="/home/schen123/projects/rrg-guanuofa/schen123/kinases/predictions/predictions_dataset"
predictions_path="/home/schen123/projects/rrg-guanuofa/schen123/kinases/predictions/predicted_results"
step_1_path=os.path.join(predictions_path,"step_1/both")
step_2_path=os.path.join(predictions_path,"step_2/both")
step_3_path=os.path.join(predictions_path,"step_3/both")
step_4_path=os.path.join(predictions_path,"step_4/both")

def get_small_large(dir_path,selected_substr,small_parts):
  all_f=os.listdir(dir_path)
  i_files={}
  
  for i in small_parts:
    f_i=get_f_selected(all_f,f"{selected_substr}_small_{i}")
    i_files[i]=f_i
    if i==0:
      i_files[0].append("2026_12_09_train_test_small_0_last_200000_predicted_02_1500_v3_1.csv")
  for i in i_files:
    print(i,i_files[i],len(i_files[i]))
  print()
  i_df=get_i_df(dir_path,i_files)

  small_0_last_200000_0_df=pd.read_csv(os.path.join(dir_path,"2026_12_09_train_test_small_0_last_200000_predicted_02_1500_v3_0.csv"))
  small_0_last_200000_1_df=pd.read_csv(os.path.join(dir_path,"2026_12_09_train_test_small_0_last_200000_predicted_02_1500_v3_1.csv"))
  small_0_last_200000_2_df=pd.read_csv(os.path.join(dir_path,"2026_12_09_train_test_small_0_last_200000_predicted_02_1500_v3_2.csv"))
  print(len(small_0_last_200000_0_df),len(small_0_last_200000_1_df),len(small_0_last_200000_2_df))
  
  small_df=None
  for i in i_df:
    if small_df is None:
      small_df=i_df[i]
    else:
      small_df=pd.concat([small_df,i_df[i]])

  large_df=pd.read_csv(os.path.join(dir_path,"2026_12_09_train_test_large_predicted_02_v2.csv"))

  for i in i_df:
    print(i,len(i_df[i]),i_df[i].columns)

  print(len(large_df),large_df.columns)
  small_df=small_df[["seq_id","seq","pred"]]
  large_df=large_df[["seq_id","seq","label"]]
  large_df.columns=small_df.columns
  small_large_df=pd.concat([small_df,large_df])
  print(len(small_large_df),np.unique(small_large_df["seq_id"]).shape,np.unique(small_large_df["seq"]).shape)
  small_large_df.index=small_large_df["seq_id"].values
  return small_large_df
  
def get_f_selected(all_f,selected_str):
  f_selected=[]
  for f in all_f:
    if selected_str in f and "last_200000" not in f:
      f_selected.append(f)

  return f_selected

def get_i_df(dir_path,all_f):
  i_df={}
  for i in all_f:
    df_i=None
    for f in all_f[i]:
      df_f=pd.read_csv(os.path.join(dir_path,f))
      if df_i is None:
        df_i=df_f
      else:
        df_i=pd.concat([df_i,df_f])
    i_df[i]=df_i
  return i_df
  
def get_train_test(dir_path):
  all_f=os.listdir(dir_path)
  train_f=[f for f in all_f if "train" in f]
  train_df=None
  for f in train_f:
    df=pd.read_csv(os.path.join(dir_path,f))
    if train_df is None:
      train_df=df
    else:
      train_df=pd.concat([train_df,df])
  test_df=pd.read_csv(os.path.join(dir_path,"2026_12_09_test_predicted_02.csv"))
  print("Train:",len(train_df),train_df.columns)
  print("Test:",len(test_df),test_df.columns)
  train_test_df=pd.concat([train_df,test_df])
  print(len(train_test_df),np.unique(train_test_df["seq_id"]).shape,np.unique(train_test_df["seq"]).shape)
  train_df.index=train_df["seq_id"].values
  test_df.index=test_df["seq_id"].values
  return train_df, test_df


def get_train_test_dataset(dir_path):
  train_df=pd.read_csv(os.path.join(dir_path,"train/train.csv"))
  test_df=pd.read_csv(os.path.join(dir_path,"test/test.csv"))
  print(len(train_df),len(test_df))
  train_df.index=train_df["seq_id"].values
  test_df.index=test_df["seq_id"].values
  return train_df,test_df

def get_accuracy(true_label,pred_label):
  return np.sum(true_label==pred_label)/len(true_label)

def get_metrics(y_true,y_pred,label):
  acc=accuracy_score(y_true=y_true,y_pred=y_pred)
  precision=precision_score(y_true=y_true,y_pred=y_pred,average='macro',labels=[label])
  recall=recall_score(y_true=y_true,y_pred=y_pred,average='macro',labels=[label])
  f1=f1_score(y_true=y_true,y_pred=y_pred,average="macro",labels=[label])
  return acc,precision,recall,f1
  
def get_confusion_matrix(y_true,y_pred,label):
  # tp=np.sum(y_true==y_pred)
  # tn=np.sum(y_true!=y_pred)
  # return cm[0],cm[1],cm[2],cm[3]
  cm=multilabel_confusion_matrix(y_true=y_true,y_pred=y_pred,labels=[label])[0]
  tn,fp,fn,tp=cm.ravel()
  return tn,fp,fn,tp
  
# small_large_df_1=get_small_large(step_1_path,"train_test",[0,1])
# print()
# small_large_df_2=get_small_large(step_2_path,"train_test",[0,1])
# print()
train_df_3,test_df_3=get_train_test(step_3_path)
print()
train_df_4,test_df_4=get_train_test(step_4_path)
print()

# step_1_train,step_1_test=get_train_test_dataset(step_1_train_test_path)
# step_2_train,step_2_test=get_train_test_dataset(step_2_train_test_path)
step_3_train,step_3_test=get_train_test_dataset(step_3_train_test_path)
step_4_train,step_4_test=get_train_test_dataset(step_4_train_test_path)
print()

# train_df_1=small_large_df_1.loc[step_1_train.index]
# test_df_1=small_large_df_1.loc[step_1_test.index]
# train_df_2=small_large_df_2.loc[step_2_train.index]
# test_df_2=small_large_df_2.loc[step_2_test.index]
train_df_3=train_df_3.loc[step_3_train.index]
test_df_3=test_df_3.loc[step_3_test.index]
train_df_4=train_df_4.loc[step_4_train.index]
test_df_4=test_df_4.loc[step_4_test.index]

step_datasets={# "step_1":{"train":[step_1_train,train_df_1],"test":[step_1_test,test_df_1]},
               # "step_2":{"train":[step_2_train,train_df_2],"test":[step_2_test,test_df_2]},
               "step_3":{"train":[step_3_train,train_df_3],"test":[step_3_test,test_df_3]},
               "step_4":{"train":[step_4_train,train_df_4],"test":[step_4_test,test_df_4]}}

with open("../../multiclass_files/family_label.json","r") as f:
  family_label=json.load(f)
with open("../../multiclass_files/label.json","r") as f:
  ko_label=json.load(f)
label_family={}
for family in family_label:
  label=family_label[family]
  assert label not in label_family
  label_family[int(label)]=family
label_ko={}
for ko in ko_label:
  label=ko_label[ko]
  assert label not in label_ko
  label_ko[int(label)]=ko
label_family[10]="Other families"
print(len(label_family),len(label_ko))

step_individual_class_performance={}
for step in step_datasets:
  step_individual_class_performance[step]={"label":[],"class":[],"split":[],"num_samples":[],"accuracy":[],"precision":[],"recall":[],"f1_score":[],"tn":[],"fp":[],"fn":[],"tp":[]}
  for k in step_datasets[step]:
    print(step,k)
    datasets=step_datasets[step][k]
    same=datasets[0].index==datasets[1].index
    print(np.sum(same),np.sum(~same))
    pred_column="top1_label"
    acc=accuracy_score(y_true=datasets[0]["label"].values,y_pred=datasets[1][pred_column].values)
    print(f"Accuracy:",acc)
  print()
  
  train_same=step_datasets[step]["train"][0].index==step_datasets[step]["train"][1].index
  test_same=step_datasets[step]["test"][0].index==step_datasets[step]["test"][1].index
  print("Train:",np.sum(train_same),np.sum(~train_same))
  print("Test:",np.sum(test_same),np.sum(~test_same))
  
  train_true=step_datasets[step]["train"][0]["label"].astype(int).values
  train_pred=step_datasets[step]["train"][1][pred_column].astype(int).values
  test_true=step_datasets[step]["test"][0]["label"].astype(int).values
  test_pred=step_datasets[step]["test"][1][pred_column].astype(int).values

  unique_label=np.unique(train_true)
  print("Number of unique labels in training set:",len(unique_label))
  for label in unique_label:
    train_chosen=train_true==label
    train_true_label=train_true[train_chosen]
    train_pred_label=train_pred[train_chosen]
    test_chosen=test_true==label
    test_true_label=test_true[test_chosen]
    test_pred_label=test_pred[test_chosen]
    print(label,np.sum(train_chosen),len(train_true_label),len(train_pred_label),np.sum(test_chosen),len(test_true_label),len(test_pred_label))
    
    train_true_label_b=np.zeros(len(train_true_label),dtype=np.int8)
    train_pred_label_b=np.zeros(len(train_true_label),dtype=np.int8)
    test_true_label_b=np.zeros(len(test_true_label),dtype=np.int8)
    test_pred_label_b=np.zeros(len(test_true_label),dtype=np.int8)
    
    train_label_index=train_true_label==label
    train_true_label_b[train_label_index]=1
    train_pred_index=train_pred_label==label
    train_pred_label_b[train_pred_index]=1

    test_label_index=test_true_label==label
    test_true_label_b[test_label_index]=1
    test_pred_index=test_pred_label==label
    test_pred_label_b[test_pred_index]=1
    
    train_acc,train_precision,train_recall,train_f1=get_metrics(y_true=train_true_label,y_pred=train_pred_label,label=label)
    train_tn,train_fp,train_fn,train_tp=get_confusion_matrix(y_true=train_true_label,y_pred=train_pred_label,label=label)
    
    test_acc="NA"
    test_precision="NA"
    test_recall="NA"
    test_f1="NA"
    test_tn="NA"
    test_fp="NA"
    test_fn="NA"
    test_tp="NA"
    if len(test_true_label)>0:
      test_acc,test_precision,test_recall,test_f1=get_metrics(y_true=test_true_label,y_pred=test_pred_label,label=label)
      test_tn,test_fp,test_fn,test_tp=get_confusion_matrix(y_true=test_true_label,y_pred=test_pred_label,label=label)
      
    if step=="step_3":
      current_class=label_family[int(label)]
    elif step=="step_4":
      current_class=label_ko[int(label)]

    step_individual_class_performance[step]["label"].append(label)
    step_individual_class_performance[step]["label"].append(label)
    step_individual_class_performance[step]["class"].append(current_class)
    step_individual_class_performance[step]["class"].append(current_class)
    step_individual_class_performance[step]["split"].append("train")
    step_individual_class_performance[step]["split"].append("test")
    step_individual_class_performance[step]["num_samples"].append(np.sum(train_chosen))
    step_individual_class_performance[step]["num_samples"].append(np.sum(test_chosen))
    metrics={"accuracy":[train_acc,test_acc],
             "precision":[train_precision,test_precision],
             "recall":[train_recall,test_recall],
             "f1_score":[train_f1,test_f1],
             "tn":[train_tn,test_tn],
             "fp":[train_fp,test_fp],
             "fn":[train_fn,test_fn],
             "tp":[train_fp,test_fp]}
    for metric in metrics:
      train_metric=metrics[metric][0]
      test_metric=metrics[metric][1]
      step_individual_class_performance[step][metric].append(train_metric)
      step_individual_class_performance[step][metric].append(test_metric)
  
  print()

print(step_individual_class_performance.keys())
print(pd.DataFrame(step_individual_class_performance["step_3"]))
print(pd.DataFrame(step_individual_class_performance["step_4"]))
