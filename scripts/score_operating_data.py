import csv
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUTPUTS = ROOT / "analysis" / "outputs"
ANALYSIS = ROOT / "analysis"

SEED = "20260529"

WORKSTREAMS = [
    "Planning",
    "Investment",
    "Programmatic",
    "Analytics",
    "Ad Operations",
    "Media Operations",
    "Finance",
    "Foundational Data",
    "AI and Automation",
]

WORKFLOWS = [
    {
        "workflow_id": "WF-001",
        "workflow_name": "Client brief to channel plan",
        "stage": "Planning intake",
        "primary_team": "Planning",
        "upstream_team": "Client lead",
        "downstream_team": "Investment",
        "trigger": "Approved client brief enters planning queue",
        "decision_point": "Which audiences, channels, and budget guardrails move into plan build",
        "data_dependency": "Audience taxonomy, client objectives, historical spend, reach curves",
        "pain_point": "Planner context is retyped into channel plan templates",
        "divergence_type": "Accumulated drift",
        "interview_count": 7,
        "handoff_risk": 82,
        "confidence": 86,
        "blueprint_status": "Validated",
    },
    {
        "workflow_id": "WF-002",
        "workflow_name": "Channel plan to investment brief",
        "stage": "Plan handoff",
        "primary_team": "Investment",
        "upstream_team": "Planning",
        "downstream_team": "Programmatic",
        "trigger": "Planner marks channel plan ready for investment review",
        "decision_point": "Which package, partner, and market constraints are binding",
        "data_dependency": "Inventory marketplace, negotiated rates, partner exclusions",
        "pain_point": "Investment teams receive inconsistent constraint language",
        "divergence_type": "Useful specialization",
        "interview_count": 6,
        "handoff_risk": 71,
        "confidence": 79,
        "blueprint_status": "Draft",
    },
    {
        "workflow_id": "WF-003",
        "workflow_name": "Programmatic activation QA",
        "stage": "Activation",
        "primary_team": "Programmatic",
        "upstream_team": "Investment",
        "downstream_team": "Ad Operations",
        "trigger": "Programmatic package enters trafficking checklist",
        "decision_point": "Whether campaign can launch or needs setup correction",
        "data_dependency": "DSP setup, creative tags, placement taxonomy, spend caps",
        "pain_point": "QA exceptions are tracked outside the launch plan",
        "divergence_type": "Accumulated drift",
        "interview_count": 8,
        "handoff_risk": 88,
        "confidence": 91,
        "blueprint_status": "Validated",
    },
    {
        "workflow_id": "WF-004",
        "workflow_name": "Ad server trafficking to launch approval",
        "stage": "Activation",
        "primary_team": "Ad Operations",
        "upstream_team": "Programmatic",
        "downstream_team": "Media Operations",
        "trigger": "Trafficking package is submitted with creative and placement metadata",
        "decision_point": "Whether tags, dates, taxonomy, and pacing controls are launch ready",
        "data_dependency": "Ad server campaign shell, naming rules, creative status, launch calendar",
        "pain_point": "Approvals are split between chat, spreadsheets, and ticket comments",
        "divergence_type": "Accumulated drift",
        "interview_count": 9,
        "handoff_risk": 90,
        "confidence": 88,
        "blueprint_status": "Validated",
    },
    {
        "workflow_id": "WF-005",
        "workflow_name": "Daily pacing exception review",
        "stage": "Optimization",
        "primary_team": "Media Operations",
        "upstream_team": "Ad Operations",
        "downstream_team": "Analytics",
        "trigger": "Spend, delivery, or KPI variance crosses threshold",
        "decision_point": "Whether to rebalance spend, escalate, or wait for more signal",
        "data_dependency": "Pacing feed, platform spend, booked budget, KPI goal, delivery calendar",
        "pain_point": "Teams disagree on which exception list is authoritative",
        "divergence_type": "Accumulated drift",
        "interview_count": 10,
        "handoff_risk": 86,
        "confidence": 84,
        "blueprint_status": "Validated",
    },
    {
        "workflow_id": "WF-006",
        "workflow_name": "Performance insight to client narrative",
        "stage": "Reporting",
        "primary_team": "Analytics",
        "upstream_team": "Media Operations",
        "downstream_team": "Planning",
        "trigger": "Weekly performance readout is due",
        "decision_point": "Which drivers, caveats, and optimization actions enter client narrative",
        "data_dependency": "Attribution table, KPI definitions, channel taxonomy, prior readout notes",
        "pain_point": "Analysts spend review time reconciling definitions instead of writing insight",
        "divergence_type": "Useful specialization",
        "interview_count": 7,
        "handoff_risk": 77,
        "confidence": 81,
        "blueprint_status": "Draft",
    },
    {
        "workflow_id": "WF-007",
        "workflow_name": "Invoice reconciliation and makegood review",
        "stage": "Finance close",
        "primary_team": "Finance",
        "upstream_team": "Investment",
        "downstream_team": "Media Operations",
        "trigger": "Vendor invoice arrives against booked media plan",
        "decision_point": "Whether invoice clears, requires makegood, or needs partner correction",
        "data_dependency": "Insertion order, delivered impressions, actualized cost, makegood log",
        "pain_point": "Finance lacks direct visibility into launch changes and delivery exceptions",
        "divergence_type": "Accumulated drift",
        "interview_count": 5,
        "handoff_risk": 83,
        "confidence": 76,
        "blueprint_status": "Draft",
    },
    {
        "workflow_id": "WF-008",
        "workflow_name": "Client onboarding taxonomy setup",
        "stage": "Data foundation",
        "primary_team": "Foundational Data",
        "upstream_team": "Planning",
        "downstream_team": "Analytics",
        "trigger": "New client or brand enters portal setup",
        "decision_point": "Which taxonomy, identifiers, and reporting entities become required",
        "data_dependency": "Client hierarchy, brand taxonomy, channel taxonomy, reporting cadence",
        "pain_point": "Taxonomy standards are discovered after teams have already built workarounds",
        "divergence_type": "Accumulated drift",
        "interview_count": 6,
        "handoff_risk": 85,
        "confidence": 82,
        "blueprint_status": "Validated",
    },
    {
        "workflow_id": "WF-009",
        "workflow_name": "Automation candidate intake",
        "stage": "AI opportunity",
        "primary_team": "AI and Automation",
        "upstream_team": "Media Operations",
        "downstream_team": "Product Owner",
        "trigger": "Practitioner flags repetitive work during discovery session",
        "decision_point": "Whether to automate, assist, template, or leave human-led",
        "data_dependency": "Task frequency, input structure, exception rate, risk classification",
        "pain_point": "Automation ideas are not linked back to the workflow evidence that produced them",
        "divergence_type": "Accumulated drift",
        "interview_count": 8,
        "handoff_risk": 79,
        "confidence": 87,
        "blueprint_status": "Validated",
    },
    {
        "workflow_id": "WF-010",
        "workflow_name": "Portal adoption feedback loop",
        "stage": "Adoption",
        "primary_team": "Product Owner",
        "upstream_team": "XMOS Portal",
        "downstream_team": "Practitioner leads",
        "trigger": "Released feature has two full usage cycles",
        "decision_point": "Whether low usage is awareness, usability, or product fit",
        "data_dependency": "Feature usage events, role segment, task completion, feedback tags",
        "pain_point": "Feature engagement is measured separately from the workflow problem it was meant to solve",
        "divergence_type": "Accumulated drift",
        "interview_count": 5,
        "handoff_risk": 74,
        "confidence": 78,
        "blueprint_status": "Draft",
    },
]

REQUIREMENT_TEMPLATES = [
    ("REQ-001", "Brief intake should carry structured objectives into plan build", "Functional", "WF-001", 92, 76, 88, 72, "Validated"),
    ("REQ-002", "Planner handoff should show channel constraints before investment review", "Functional", "WF-002", 84, 71, 81, 69, "Needs practitioner review"),
    ("REQ-003", "Programmatic launch QA should store exceptions in the launch record", "Functional", "WF-003", 95, 82, 91, 77, "Validated"),
    ("REQ-004", "Trafficking approval should require taxonomy, creative, and date completeness", "Acceptance criteria", "WF-004", 94, 79, 90, 74, "Validated"),
    ("REQ-005", "Pacing exception queue should identify authoritative source and owner", "Functional", "WF-005", 90, 75, 89, 73, "Validated"),
    ("REQ-006", "Weekly insight builder should pull metric definitions into narrative review", "Reporting", "WF-006", 82, 70, 80, 68, "Needs practitioner review"),
    ("REQ-007", "Invoice reconciliation should expose launch changes and delivery exceptions", "Functional", "WF-007", 88, 66, 79, 63, "Needs data dependency"),
    ("REQ-008", "Client onboarding should enforce taxonomy before reporting setup", "Data dependency", "WF-008", 91, 80, 86, 76, "Validated"),
    ("REQ-009", "Automation intake should link candidate ideas to source workflow evidence", "AI assist", "WF-009", 86, 78, 84, 71, "Validated"),
    ("REQ-010", "Adoption review should connect feature usage to the original workflow pain", "Product analytics", "WF-010", 78, 74, 77, 70, "Draft"),
    ("REQ-011", "Backlog item should include affected teams and handoff owner", "Functional spec", "WF-001", 87, 77, 84, 73, "Validated"),
    ("REQ-012", "Requirements repository should flag divergence type and rationale", "Functional spec", "WF-002", 81, 69, 78, 66, "Draft"),
    ("REQ-013", "Launch checklist should preserve comments as structured validation evidence", "Acceptance criteria", "WF-004", 89, 72, 85, 69, "Needs practitioner review"),
    ("REQ-014", "Pacing alert should separate data latency from true performance variance", "Data dependency", "WF-005", 93, 68, 82, 65, "Needs data dependency"),
    ("REQ-015", "Reporting readout should show taxonomy freshness and caveats", "Reporting", "WF-006", 80, 72, 79, 68, "Draft"),
    ("REQ-016", "Finance review should tie invoice status to insertion order and delivery source", "Data dependency", "WF-007", 85, 64, 76, 61, "Needs data dependency"),
    ("REQ-017", "Portal should require stakeholder validation before promoting requirement status", "Governance", "WF-010", 83, 81, 82, 75, "Validated"),
    ("REQ-018", "AI suggested action should disclose input evidence and human review state", "AI assist", "WF-009", 88, 74, 86, 67, "Needs practitioner review"),
]

ADOPTION_FEATURES = [
    ("FEAT-001", "Structured brief intake", "Planning", 74, 68, 13, "Awareness", "Add planner lead walkthrough and pin intake checklist"),
    ("FEAT-002", "Launch QA exception log", "Ad Operations", 81, 79, 7, "Usability", "Reduce duplicate fields and add one-click exception closeout"),
    ("FEAT-003", "Pacing source selector", "Media Operations", 58, 52, 21, "Fit", "Revisit source hierarchy with operations and analytics leads"),
    ("FEAT-004", "Taxonomy readiness gate", "Foundational Data", 69, 73, 10, "Awareness", "Show gate status inside onboarding setup"),
    ("FEAT-005", "AI automation intake", "AI and Automation", 63, 61, 17, "Usability", "Pre-fill workflow evidence from discovery notes"),
    ("FEAT-006", "Invoice exception context", "Finance", 47, 44, 26, "Fit", "Add finance-specific view before wider rollout"),
]


def write_csv(path, fieldnames, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def requirement_rows():
    rows = []
    for req_id, title, req_type, workflow_id, user_impact, feasibility, alignment, data_ready, validation in REQUIREMENT_TEMPLATES:
        workflow = next(item for item in WORKFLOWS if item["workflow_id"] == workflow_id)
        ai_fit = 62 + (user_impact + data_ready) % 24
        ambiguity = max(4, 100 - int((feasibility + validation_score(validation)) / 2))
        acceptance_criteria = 3 + (user_impact + feasibility) % 5
        priority_score = round(
            user_impact * 0.34
            + feasibility * 0.18
            + alignment * 0.22
            + data_ready * 0.16
            + validation_score(validation) * 0.10
            - ambiguity * 0.08,
            1,
        )
        rows.append(
            {
                "requirement_id": req_id,
                "workflow_id": workflow_id,
                "title": title,
                "requirement_type": req_type,
                "primary_team": workflow["primary_team"],
                "user_story": f"As a member of the {workflow['primary_team']} team, I need the portal to support this requirement so that XMOS reflects the actual handoff and reduces rework.",
                "acceptance_criteria_count": acceptance_criteria,
                "user_impact": user_impact,
                "technical_feasibility": feasibility,
                "strategic_alignment": alignment,
                "data_readiness": data_ready,
                "ai_fit": ai_fit,
                "ambiguity_risk": ambiguity,
                "validation_status": validation,
                "priority_score": priority_score,
                "recommended_decision": decision(priority_score, validation, data_ready),
            }
        )
    return sorted(rows, key=lambda row: row["priority_score"], reverse=True)


def validation_score(status):
    return {
        "Validated": 92,
        "Needs practitioner review": 68,
        "Needs data dependency": 56,
        "Draft": 48,
    }[status]


def decision(priority, validation, data_ready):
    if validation == "Validated" and data_ready >= 72 and priority >= 78:
        return "Build next"
    if data_ready < 68:
        return "Resolve data dependency"
    if validation != "Validated":
        return "Validate with practitioners"
    return "Keep in backlog"


def data_ai_rows(requirements):
    rows = []
    for row in requirements:
        input_structure = "Structured" if int(row["data_readiness"]) >= 72 else "Partially structured"
        exception_rate = max(5, 34 - int(row["technical_feasibility"]) // 4)
        automation_value = round(int(row["ai_fit"]) * 0.45 + int(row["user_impact"]) * 0.35 + (100 - exception_rate) * 0.20, 1)
        human_review = "Required" if row["requirement_type"] in ["AI assist", "Finance", "Governance"] or exception_rate > 16 else "Recommended"
        rows.append(
            {
                "requirement_id": row["requirement_id"],
                "workflow_id": row["workflow_id"],
                "data_source": source_for_team(row["primary_team"]),
                "taxonomy_maturity": maturity(int(row["data_readiness"])),
                "api_dependency": api_dependency(row["primary_team"]),
                "input_structure": input_structure,
                "exception_rate": exception_rate,
                "automation_value": automation_value,
                "human_review": human_review,
                "readiness_decision": ai_decision(automation_value, row["data_readiness"], exception_rate),
            }
        )
    return sorted(rows, key=lambda row: row["automation_value"], reverse=True)


def source_for_team(team):
    return {
        "Planning": "Planning brief and audience taxonomy",
        "Investment": "Inventory marketplace and rate table",
        "Programmatic": "DSP setup and package metadata",
        "Ad Operations": "Ad server campaign shell",
        "Media Operations": "Pacing feed and booked budget",
        "Analytics": "Attribution table and KPI definitions",
        "Finance": "Insertion order and invoice ledger",
        "Foundational Data": "Client hierarchy and taxonomy registry",
        "AI and Automation": "Workflow observation and task inventory",
        "Product Owner": "Portal usage event stream",
    }.get(team, "Portal operating record")


def api_dependency(team):
    return {
        "Planning": "Brief intake API",
        "Investment": "Partner inventory API",
        "Programmatic": "DSP metadata export",
        "Ad Operations": "Ad server trafficking API",
        "Media Operations": "Pacing warehouse table",
        "Analytics": "BI semantic layer",
        "Finance": "Finance reconciliation extract",
        "Foundational Data": "Taxonomy registry service",
        "AI and Automation": "Automation candidate registry",
        "Product Owner": "Product analytics event stream",
    }.get(team, "Portal service")


def maturity(score):
    if score >= 76:
        return "Ready"
    if score >= 68:
        return "Needs standardization"
    return "Blocked by dependency"


def ai_decision(value, data_ready, exception_rate):
    if value >= 78 and int(data_ready) >= 72 and exception_rate <= 16:
        return "Candidate for AI assist"
    if int(data_ready) < 68:
        return "Fix data foundation first"
    return "Template or rules automation"


def stakeholder_rows(requirements):
    rows = []
    for row in requirements:
        rows.append(
            {
                "validation_id": row["requirement_id"].replace("REQ", "VAL"),
                "requirement_id": row["requirement_id"],
                "stakeholder_group": row["primary_team"],
                "validation_method": "Working session" if row["validation_status"] == "Validated" else "Follow-up interview",
                "open_question": open_question(row),
                "confidence": validation_score(row["validation_status"]),
                "close_loop_action": close_loop(row),
            }
        )
    return rows


def open_question(row):
    if row["validation_status"] == "Validated":
        return "Confirm release note language and owner handoff"
    if row["validation_status"] == "Needs data dependency":
        return "Which source is authoritative and when is it available"
    if row["validation_status"] == "Needs practitioner review":
        return "Does this acceptance criteria match the actual handoff"
    return "Who owns the next validation session"


def close_loop(row):
    if row["recommended_decision"] == "Build next":
        return "Move to sprint-ready review with Product Owner"
    if row["recommended_decision"] == "Resolve data dependency":
        return "Schedule Foundational Data dependency review"
    if row["recommended_decision"] == "Validate with practitioners":
        return "Run practitioner playback and update acceptance criteria"
    return "Hold in backlog with owner and revisit date"


def adoption_rows():
    rows = []
    for feature_id, feature_name, team, usage, completion, friction, reason, action in ADOPTION_FEATURES:
        health = round(usage * 0.42 + completion * 0.38 + (100 - friction) * 0.20, 1)
        rows.append(
            {
                "feature_id": feature_id,
                "feature_name": feature_name,
                "primary_team": team,
                "weekly_active_usage": usage,
                "task_completion": completion,
                "friction_events": friction,
                "underutilization_reason": reason,
                "adoption_health": health,
                "recommended_action": action,
            }
        )
    return sorted(rows, key=lambda row: row["adoption_health"])


def summarize(workflows, requirements, data_ai, adoption):
    build_next = [row for row in requirements if row["recommended_decision"] == "Build next"]
    data_blocked = [row for row in requirements if row["recommended_decision"] == "Resolve data dependency"]
    ai_candidates = [row for row in data_ai if row["readiness_decision"] == "Candidate for AI assist"]
    weakest_adoption = adoption[0]
    return {
        "seed": SEED,
        "workflow_count": len(workflows),
        "requirement_count": len(requirements),
        "validated_requirements": sum(1 for row in requirements if row["validation_status"] == "Validated"),
        "build_next_count": len(build_next),
        "data_dependency_count": len(data_blocked),
        "ai_candidate_count": len(ai_candidates),
        "highest_risk_workflow": max(workflows, key=lambda row: int(row["handoff_risk"])),
        "top_requirement": requirements[0],
        "weakest_adoption": weakest_adoption,
    }


def write_docs(summary):
    ANALYSIS.mkdir(exist_ok=True)
    (ANALYSIS / "analysis_plan.md").write_text(
        "\n".join(
            [
                "# Analysis Plan",
                "",
                "1. Map workflow observations by team, handoff, decision point, data dependency, pain point, and divergence type.",
                "2. Convert high-friction handoffs into requirements with user stories, acceptance criteria counts, validation status, and build recommendations.",
                "3. Score requirements using user impact, technical feasibility, strategic alignment, data readiness, practitioner validation, and ambiguity risk.",
                "4. Join requirements to data and AI readiness evidence so automation recommendations are tied to source quality and human review needs.",
                "5. Track released portal features through usage, task completion, friction events, and underutilization reason.",
            ]
        )
        + "\n"
    )
    (ANALYSIS / "executive_findings.md").write_text(
        "\n".join(
            [
                "# Executive Findings",
                "",
                f"- {summary['workflow_count']} cross-functional workflows were mapped across planning, investment, activation, reporting, finance, data, automation, and adoption stages.",
                f"- {summary['build_next_count']} requirements are sprint-ready because they combine high user impact, adequate feasibility, data readiness, and practitioner validation.",
                f"- {summary['data_dependency_count']} requirements should pause for Foundational Data review before engineering commits scope.",
                f"- {summary['ai_candidate_count']} workflow requirements are credible AI-assist candidates because input structure, data readiness, and exception rates are strong enough for assisted automation.",
                f"- The highest-risk workflow is {summary['highest_risk_workflow']['workflow_name']}, mainly because {summary['highest_risk_workflow']['pain_point'].lower()}.",
                f"- The weakest adoption signal is {summary['weakest_adoption']['feature_name']}, where the recommended close-the-loop action is to {summary['weakest_adoption']['recommended_action'].lower()}.",
            ]
        )
        + "\n"
    )
    (ANALYSIS / "sql_checks.sql").write_text(
        "\n".join(
            [
                "-- SQL checks mirror the synthetic CSV outputs in this public portfolio artifact.",
                "-- They show the validation logic a Product Analyst could run in Snowflake or a BI warehouse.",
                "",
                "-- 1. Requirements that should not enter sprint planning until data dependencies are resolved.",
                "select requirement_id, title, primary_team, data_readiness, recommended_decision",
                "from requirements_repository",
                "where recommended_decision = 'Resolve data dependency';",
                "",
                "-- 2. Validated requirements with high impact but low feasibility.",
                "select requirement_id, title, user_impact, technical_feasibility, validation_status",
                "from requirements_repository",
                "where validation_status = 'Validated'",
                "  and user_impact >= 85",
                "  and technical_feasibility < 75;",
                "",
                "-- 3. AI-assist candidates that still require human review.",
                "select requirement_id, workflow_id, automation_value, human_review, readiness_decision",
                "from data_ai_readiness",
                "where readiness_decision = 'Candidate for AI assist'",
                "  and human_review = 'Required';",
                "",
                "-- 4. Portal features where low adoption needs product follow-up.",
                "select feature_id, feature_name, primary_team, adoption_health, underutilization_reason",
                "from adoption_metrics",
                "where adoption_health < 65",
                "order by adoption_health asc;",
            ]
        )
        + "\n"
    )


def main():
    DATA.mkdir(exist_ok=True)
    OUTPUTS.mkdir(parents=True, exist_ok=True)

    workflows = WORKFLOWS
    requirements = requirement_rows()
    data_ai = data_ai_rows(requirements)
    stakeholders = stakeholder_rows(requirements)
    adoption = adoption_rows()
    summary = summarize(workflows, requirements, data_ai, adoption)

    write_csv(DATA / "workflow_observations.csv", list(workflows[0].keys()), workflows)
    write_csv(DATA / "requirements_repository.csv", list(requirements[0].keys()), requirements)
    write_csv(DATA / "data_ai_readiness.csv", list(data_ai[0].keys()), data_ai)
    write_csv(DATA / "stakeholder_validation.csv", list(stakeholders[0].keys()), stakeholders)
    write_csv(DATA / "adoption_metrics.csv", list(adoption[0].keys()), adoption)

    write_csv(OUTPUTS / "workflow_priority.csv", list(workflows[0].keys()), sorted(workflows, key=lambda row: int(row["handoff_risk"]), reverse=True))
    write_csv(OUTPUTS / "requirements_priority.csv", list(requirements[0].keys()), requirements)
    write_csv(OUTPUTS / "ai_automation_queue.csv", list(data_ai[0].keys()), data_ai)
    write_csv(OUTPUTS / "adoption_followup_queue.csv", list(adoption[0].keys()), adoption)

    payload = {
        "summary": summary,
        "workflows": workflows,
        "requirements": requirements,
        "data_ai": data_ai,
        "stakeholders": stakeholders,
        "adoption": adoption,
    }
    (OUTPUTS / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (OUTPUTS / "app_payload.json").write_text(json.dumps(payload, indent=2) + "\n")
    write_docs(summary)
    print(f"Generated XMOS workflow requirements artifact with seed {SEED}.")


if __name__ == "__main__":
    main()
