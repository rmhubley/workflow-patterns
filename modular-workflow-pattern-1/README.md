# Modular Workflow Pattern #1 

Independent cluster (Nextflow/DSL2) and server-based (Python) workflow-spec & CLI

A tiny, scaffold that demonstrates this pattern:

- **Python orchestrator** (`RepeatMasker`) for single-server usage.
- **Nextflow DSL2 pipeline** (`main.nf`) that mirrors the same stages for HPC/Cloud execution.

The Python/Nextflow workflows are kept exceedingly simple by placing all complexity into
independent modules. 

PROS:
- Running on a single server through Python interface supports more user-friendly
program logging, and error handling than the equivalent Nextflow script running
in "local" mode.
- The Nextflow implementation can be made NF-core compliant, allowing for inclusion
as a module in more complex computational pipelines.
- The complexities of installing/configuring NextFlow might be a barrier for users who
simply want to run on a single server. This would support running without a Nextflow
environment out-of-the-box.
- The independence of the implementations allows for more flexibility in evolving
the cluster-workflow should Nextflow lose popularity.

CONS:
- The workflow is implemented in two different languages, requiring maintenance
of both.
- The Python and Nextflow command-line-interfaces will be similar but not identical,
and need to be kept in sync.
- The Python implementation does not have the same level of built-in support for
cluster/cloud execution as Nextflow.

---

## Contents

- [Repository layout](#repository-layout)
- [Requirements](#requirements)
- [Quickstart (demo)](#quickstart-demo)

---

## What it does

Stages (same for both Python + Nextflow):

1. **Generate align tasks** — `generate_align_tasks.py` writes `align_tasks.json` at the top of `--project_dir`.
2. **Align fan-out** — `align_task.py` runs once per record in `align_tasks.json` (in parallel).
3. **Generate adjudication tasks** — `generate_adjudication_tasks.py` writes `adjudication_tasks.json` at the top of `--project_dir`.
4. **Adjudicate fan-out** — `adjudicate_task.py` runs once per record in `adjudication_tasks.json` (in parallel).
5. **Post-process** — `postprocess_task.py` writes a small summary under `results/SUMMARIZE/`.

All scripts accept the **same base CLI**:

```
--sequence <file>   --project_dir <dir>   --species <string>
```

`--project_dir` is created if it doesn't exist.

---

## Repository layout

```
.
├─ main.nf                               # Nextflow DSL2 pipeline (mirrors Python orchestrator)
├─ nextflow_schema.json                  # Param schema (validates --sequence/--project_dir/--species)
├─ RepeatMasker                          # Python orchestrator (single-server path)
├─ generate_align_tasks.py               # writes project_dir/align_tasks.json
├─ align_task.py                         # consumes one align task
├─ generate_adjudication_tasks.py        # writes project_dir/adjudication_tasks.json
├─ adjudicate_task.py                    # consumes one adjudication task
├─ postprocess_task.py                   # final summary step
└─ data/example.fa                       # tiny demo input
```

> Tip: You may also place helper scripts in a `bin/` folder and make them executable; Nextflow adds `bin/` to `PATH` automatically for all processes.

---

## Requirements

- **Python** 3.8+
- **Nextflow** 25.04.x (tested). Other recent versions likely fine; pin if needed.
- Bash / POSIX shell

Optional (recommended):

- A Python virtual environment for running helper scripts locally.

---

## Quickstart (demo)

Create a project directory and run both paths end-to-end.

```bash
# (1) Python orchestrator demo
./RepeatMasker \
  --sequence data/example.fa \
  --project_dir my_project \
  --species human

# (2) Nextflow pipeline demo (mirrors the same stages)
nextflow run . \
  --sequence data/example.fa \
  --project_dir my_project_nf \
  --species human

# Contain all Nextflow artifacts under the project dir (optional)
mkdir -p my_project_nf && cd my_project_nf
nextflow run .. \
  --sequence ../data/example.fa \
  --project_dir "$(pwd)" \
  --species human \
  -work-dir work \
  -log logs/nextflow.log
```


