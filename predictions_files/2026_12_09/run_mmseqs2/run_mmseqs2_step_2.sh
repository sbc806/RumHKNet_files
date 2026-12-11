#!/bin/bash
#SBATCH --account=rrg-guanuofa
#SBATCH --cpus-per-task=4
#SBATCH --mem=32G
#SBATCH --time=1-0
#SBATCH --job-name=step-2-mmseqs2
#SBATCH --output=output/step_2_mmseqs2_%j.out
#SBATCH --err=output/step_2_mmseqs2_%j.err

module load mmseqs2/17-b804f StdEnv/2023 cudacore/.12.6.3

cd /home/schen123/projects/rrg-guanuofa/schen123/kinases/2026_12_09_kinases_dataset/fasta/extra_p_2_class_v3_kinases_only

mmseqs easy-search test.fasta train.fasta step_2_results.tsv step_2_tmp -c 0.8 --cov-mode 0 --format-mode 4
