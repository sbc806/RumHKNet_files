import argparse
import os as os
import pandas as pd
import numpy as np
import torch

dir_path="/home/schen123/projects/rrg-guanuofa/schen123/kinases/sbc806/MicroHK/models"

step_class={"step_1":"binary_class","step_2":"binary_class","step_3":"multi_class","step_4":"multi_class"}
# step_class={"step_1":"binary_class"}
for step in step_class:
  print(step)
  model_path=os.path.join(dir_path,f"{step}/both/{step_class[step]}/seq_level/microhk/seq_matrix")
  microhk_args=torch.load(os.path.join(model_path,"training_args_original.bin"),weights_only=False)
  print(microhk_args.__dict__)
  print()
  microhk_args_dict=microhk_args.__dict__
  for each_arg in microhk_args_dict:
    arg_value=microhk_args_dict[each_arg]

    assert "lucaprot" not in each_arg
    assert "LucaProt" not in each_arg
    assert "lucapcycle" not in each_arg
    assert "LucaPCycle" not in each_arg
    assert "rumhknet" not in each_arg
    assert "RumHKNet" not in each_arg

    if isinstance(arg_value,str):
      assert "LucaProt" not in arg_value
      assert "lucapcycle" not in arg_value
      assert "LucaPCycle" not in arg_value
      assert "rumhknet" not in arg_value
      assert "RumHKNet" not in arg_value

      if "lucaprot" in arg_value:
        print("Replacing:",each_arg,arg_value)
        microhk_args_dict[each_arg]=arg_value.replace("lucaprot","microhk")
        print("Replaced:",each_arg,microhk_args_dict[each_arg])
  torch.save(argparse.Namespace(**microhk_args_dict),os.path.join(model_path,"training_args.bin"))
  print()
