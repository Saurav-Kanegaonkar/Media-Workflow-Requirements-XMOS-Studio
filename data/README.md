# Data Notes

All CSV files in this folder are deterministic synthetic data for a public Product Analyst portfolio artifact. They do not represent real agency performance, client records, media spend, campaign delivery, financial records, internal backlog items, portal telemetry, or practitioner interviews.

The generator is `scripts/score_operating_data.py` with fixed seed `20260529`. The generated structure is modeled on a media agency operating portal program where discovery, requirements, foundational data, AI automation, and adoption measurement have to stay connected.

## Tables

- `workflow_observations.csv`: service blueprint style workflow findings with stages, teams, triggers, decision points, data dependencies, pain points, divergence type, interview count, handoff risk, confidence, and blueprint status.
- `requirements_repository.csv`: requirement records with user stories, acceptance criteria counts, user impact, technical feasibility, strategic alignment, data readiness, AI fit, ambiguity risk, validation state, priority score, and recommended decision.
- `data_ai_readiness.csv`: data source, taxonomy maturity, API dependency, input structure, exception rate, automation value, human review state, and AI readiness decision for each requirement.
- `stakeholder_validation.csv`: practitioner validation method, open question, confidence, and close-loop action for each requirement.
- `adoption_metrics.csv`: released feature usage, task completion, friction, underutilization reason, adoption health, and recommended action.

## Synthetic Assumptions

- Higher user impact and strategic alignment increase backlog priority.
- Low data readiness, low practitioner validation, and high ambiguity reduce sprint readiness.
- AI automation is recommended only when data is structured enough, exception rates are manageable, and human review is explicit.
- Low feature usage is interpreted through a product lens: awareness, usability, or product fit.
