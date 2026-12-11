#!/bin/bash
#SBATCH --account=rrg-guanuofa
#SBATCH --cpus-per-task=4
#SBATCH --mem=32G
#SBATCH --time=6:0:0
#SBATCH --job-name=step-4-mmseqs2
#SBATCH --output=output/step_4_mmseqs2_%j.out
#SBATCH --err=output/step_4_mmseqs2_%j.err

module load mmseqs2/17-b804f StdEnv/2023 cudacore/.12.6.3

cd /home/schen123/projects/rrg-guanuofa/schen123/kinases/2026_12_09_kinases_dataset/fasta/extra_p_133_class_v3_batch

mmseqs easy-search test.fasta train.fasta step_4_results.tsv step_4_tmp -c 0.8 --cov-mode 0 --format-mode 4
