# LLM-based Log Anomaly Detection and Root Cause Analysis for Kubernetes Microservices

M.Tech (AI) Industrial Project

## Overview
Microservice applications generate large volumes of logs, which makes manual troubleshooting slow. This project aims to detect abnormal log behaviour using a Large Language Model (LLM) and to identify the likely root cause service using a Bayesian network.

## Objectives
- Deploy a microservices application on Kubernetes
- Inject faults and collect logs and traces
- Detect log anomalies using a fine-tuned small LLM
- Rank likely root cause services using a Bayesian network
- Evaluate using precision, recall and F1-score

## Architecture
```mermaid
flowchart LR
    A[Microservices on Kubernetes] --> B[Logs and Traces]
    C[Chaos Mesh and Locust] --> A
    B --> D[LLM Anomaly Detection]
    D --> E[Bayesian Network RCA]
    E --> F[Grafana Dashboard]
```

## Tech Stack
| Area | Tools |
|---|---|
| Platform | Docker, Kubernetes (kind), GitHub Codespaces |
| Application | Sock Shop |
| Testing | Chaos Mesh, Locust |
| Observability | Loki, Tempo, Grafana |
| AI | Python, Hugging Face, Unsloth, sentence-transformers, pgmpy |
| Training | Google Colab |

## Base Paper
D. F. Pedroso et al., "Anomaly Detection and Root Cause Analysis in Cloud-Native Environments Using Large Language Models and Bayesian Networks," *IEEE Access*, vol. 13, pp. 77550-77564, 2025. DOI: 10.1109/ACCESS.2025.3565220

This project is a low-cost adaptation of the paper, not an exact replication.

## Project Status
- [ ] Environment setup
- [ ] Kubernetes cluster and application
- [ ] Log and trace collection
- [ ] Fault injection
- [ ] Anomaly detection model
- [ ] Root cause analysis
- [ ] Evaluation and results

## Results
## Results
Preliminary results on three injected faults (payment failure, carts failure, shipping delay).

| Method | Precision | Recall | F1-score |
|---|---|---|---|
| LLM version 1 | 0.62 | 0.80 | 0.70 |
| Unseen-template baseline | 0.96 | 0.90 | 0.93 |
| LLM version 2 | 0.97 | 0.97 | 0.97 |

**Root cause analysis:** the true cause was ranked first in all 29 detected fault windows.

**Note:** version 2 was designed after seeing version 1 results, and the Bayesian probabilities were set by hand, so this is not a blind test.
