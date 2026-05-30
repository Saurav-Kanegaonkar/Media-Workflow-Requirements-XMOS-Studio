# Data Dictionary

| File | Grain | Purpose |
| --- | --- | --- |
| `data/workflow_observations.csv` | One observed workflow or handoff | Service blueprint evidence for workflow discovery and risk ranking. |
| `data/requirements_repository.csv` | One portal requirement | Traceability from workflow evidence to user story, acceptance criteria, validation, and backlog recommendation. |
| `data/data_ai_readiness.csv` | One requirement readiness record | Foundational data and AI automation triage for each requirement. |
| `data/stakeholder_validation.csv` | One validation follow-up | Practitioner validation method, open question, confidence, and close-loop action. |
| `data/adoption_metrics.csv` | One released portal feature | Post-launch product analytics and adoption follow-up. |
| `analysis/outputs/workflow_priority.csv` | One workflow | Handoff risk ranking for service blueprint review. |
| `analysis/outputs/requirements_priority.csv` | One requirement | Backlog-ready requirement priority queue. |
| `analysis/outputs/ai_automation_queue.csv` | One requirement | Automation and data readiness queue. |
| `analysis/outputs/adoption_followup_queue.csv` | One feature | Released feature follow-up queue sorted by adoption health. |
| `analysis/outputs/app_payload.json` | Full artifact payload | Data consumed by the static front-end app. |

## Key Fields

| Field | Meaning |
| --- | --- |
| `handoff_risk` | Rules-based risk score for workflow friction, handoff ambiguity, and dependency complexity. |
| `divergence_type` | Whether a workflow difference is useful specialization or accumulated drift. |
| `user_impact` | Relative practitioner and business impact of solving the requirement. |
| `technical_feasibility` | Relative build feasibility based on dependency and implementation complexity. |
| `strategic_alignment` | Alignment with portal goals and cross-workstream needs. |
| `data_readiness` | Readiness of required source data, taxonomy, and ownership. |
| `ambiguity_risk` | Risk that engineering cannot build cleanly from the current requirement state. |
| `priority_score` | Weighted product priority score for backlog review. |
| `automation_value` | Rules-based score for whether a workflow is a good candidate for AI assist or rules automation. |
| `adoption_health` | Weighted score from weekly usage, task completion, and friction events. |
