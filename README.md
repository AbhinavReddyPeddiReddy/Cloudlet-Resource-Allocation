# Cloudlet Resource Allocation Workspace

This repository is a research workspace for cloudlet allocation and worker execution simulation. It contains multiple data snapshots, two different worker implementations, and an archived upstream project that appears to include the original end-to-end pipeline. The current workspace is not a clean runnable project yet, but it preserves the data and code artifacts needed to rebuild one.

## High-Level Goal

Simulate cloudlet scheduling onto edge workers, estimate transfer and execution times, and store results for analysis or model training.

## Repository Structure

### Core Simulation Code (root)

- Cloudlet model: [Cloudlet.py](Cloudlet.py)
- Base worker simulation: [Worker.py](Worker.py)
- Worker variants (with MIPS and bandwidth settings):
  - [Worker1.py](Worker1.py)
  - [Worker2.py](Worker2.py)
  - [Worker3.py](Worker3.py)

### Container Copy (nested)

The nested folder mirrors some files but diverges in worker behavior:

- [container/container/Cloudlet.py](container/container/Cloudlet.py)
- [container/container/Worker.py](container/container/Worker.py)
- [container/container/Worker1.py](container/container/Worker1.py)
- [container/container/Worker2.py](container/container/Worker2.py)
- [container/container/Worker3.py](container/container/Worker3.py)

### Data Assets

- Cloudlet assignments sample: [cloudlet_assignment.csv](cloudlet_assignment.csv)
- Legacy malformed data: [data.csv](data.csv)
- Cleaned snapshot: [final_cleaned_data.csv](final_cleaned_data.csv)
- Worker logs (normalized): [structured_worker_logs.csv](structured_worker_logs.csv)
- Worker logs (string bandwidth): [worker_logs.csv](worker_logs.csv), [worker_logs_update.csv](worker_logs_update.csv)
- Large training-style dataset: [container/container/data.csv](container/container/data.csv)
- Very large generated output: [container/container/output.csv](container/container/output.csv)
- Serialized model artifact: [container/container/model.joblib](container/container/model.joblib)

### Reports and References

- [Abinav (documentation-1).docx](Abinav%20(documentation-1).docx)
- [Final_report_bt13[1].docx](Final_report_bt13%5B1%5D.docx)
- [4-2_pdt-13.pdf](4-2_pdt-13.pdf)
- [FinalAbinavConference.pdf](FinalAbinavConference.pdf)
- [report_016_merged.pdf](report_016_merged.pdf)

### Archived Upstream Project

- [resource_allocation_using_machine_learning-main.zip](resource_allocation_using_machine_learning-main.zip)

This ZIP appears to contain a more complete project (cloud training module, edge orchestrator, workers package, README, and data templates). It is the likely source of the extracted files in this workspace.

## Code Behavior Summary

### Cloudlet

The cloudlet model in [Cloudlet.py](Cloudlet.py) defines a task with:

- position (1-3)
- instructions (1-300)
- size (1-30)
- high_priority (0/1)

It exposes helpers to serialize raw values and a categorical feature list used for ML-style inputs.

### Worker Simulation (root)

The base worker in [Worker.py](Worker.py) simulates:

- transfer time when cloudlet position differs from worker position
- execution time using MIPS
- prioritization of high priority cloudlets

Worker variants in [Worker1.py](Worker1.py), [Worker2.py](Worker2.py), and [Worker3.py](Worker3.py) provide different MIPS and bandwidth profiles.

### Worker Placeholders (nested)

The nested worker variants in [container/container/Worker1.py](container/container/Worker1.py), [container/container/Worker2.py](container/container/Worker2.py), and [container/container/Worker3.py](container/container/Worker3.py) are placeholder implementations that return random execution times and do not set MIPS or bandwidth. These are not compatible with the root worker logic.

## Data Schema Notes

### cloudlet_assignment.csv

Header includes:

- Cloudlet Position
- Assigned Worker
- Cloudlet Size
- Execution Time

### container/container/data.csv

No header. Rows appear to be five integer columns. Likely schema:

1. position
2. instructions
3. size
4. high_priority
5. classLabel

### container/container/output.csv

Very large dataset (tens of millions of rows). Same five-column numeric layout as data.csv. This file is not convenient for Git operations and may need to be excluded or stored with Git LFS.

### worker_logs.csv and worker_logs_update.csv

Contain worker summaries with bandwidth stored as a string, not normalized columns. The normalized variant is [structured_worker_logs.csv](structured_worker_logs.csv).

### data.csv

Malformed and not a rectangular CSV in this snapshot. Treat as legacy or discard after validation.

## Known Issues

- Root worker variants import from a missing workers package.
- Two incompatible worker implementations coexist (root vs container).
- Cloudlet categorization checks instructions twice and does not categorize size.
- The root data.csv is malformed.
- output.csv is very large and can slow down tooling.

## Running The Code (Current State)

There is no end-to-end runner in this workspace. If you want a runnable pipeline, use the ZIP as a reference and:

1. Extract [resource_allocation_using_machine_learning-main.zip](resource_allocation_using_machine_learning-main.zip).
2. Restore the original package structure (workers module and master/orchestrator).
3. Choose a single worker implementation (root or nested) and remove the other.
4. Add a small driver script to create cloudlets, assign workers, and log results.

## Suggested Cleanup Plan

- Pick a canonical implementation (root or nested) and delete the duplicate.
- Fix imports by creating a workers package or adjusting import paths.
- Document dataset schemas and remove malformed legacy files.
- Add a small runner script and a requirements file.

## License

No license file is currently present in the root. The archived ZIP includes a LICENSE file; confirm which license applies before publishing.
