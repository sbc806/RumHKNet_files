import os as os
import pandas as pd
import numpy as np
import torch

dir_path="/home/schen123/projects/rrg-guanuofa/schen123/kinases/sbc806/MicroHK/models"

# step_class={"step_1":"binary_class","step_2":"binary_class","step_3":"multi_class","step_4":"multi_class"}
step_class={"step_1":"binary_class"}
for step in step_class:
  model_path=os.path.join(dir_path,f"{step}/both/{step_class[step]}/seq_level/microhk/seq_matrix")
  microhk_args=torch.load(os.path.join(model_path,"training_args_original.bin"),weights_only=False)
  print(microhk_args.__dict__)
