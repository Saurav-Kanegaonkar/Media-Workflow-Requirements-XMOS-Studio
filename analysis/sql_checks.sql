-- SQL checks mirror the synthetic CSV outputs in this public portfolio artifact.
-- They show the validation logic a Product Analyst could run in Snowflake or a BI warehouse.

-- 1. Requirements that should not enter sprint planning until data dependencies are resolved.
select requirement_id, title, primary_team, data_readiness, recommended_decision
from requirements_repository
where recommended_decision = 'Resolve data dependency';

-- 2. Validated requirements with high impact but low feasibility.
select requirement_id, title, user_impact, technical_feasibility, validation_status
from requirements_repository
where validation_status = 'Validated'
  and user_impact >= 85
  and technical_feasibility < 75;

-- 3. AI-assist candidates that still require human review.
select requirement_id, workflow_id, automation_value, human_review, readiness_decision
from data_ai_readiness
where readiness_decision = 'Candidate for AI assist'
  and human_review = 'Required';

-- 4. Portal features where low adoption needs product follow-up.
select feature_id, feature_name, primary_team, adoption_health, underutilization_reason
from adoption_metrics
where adoption_health < 65
order by adoption_health asc;
