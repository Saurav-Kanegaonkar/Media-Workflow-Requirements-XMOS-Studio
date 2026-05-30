const state = {
  payload: null,
};

const money = new Intl.NumberFormat("en-US", { maximumFractionDigits: 0 });

function pct(value) {
  return `${Number(value).toFixed(0)}%`;
}

function byId(id) {
  return document.getElementById(id);
}

function card(title, value, detail) {
  return `
    <article class="evidence-card">
      <span>${title}</span>
      <strong>${value}</strong>
      <p>${detail}</p>
    </article>
  `;
}

function pill(value) {
  return `<span class="pill">${value}</span>`;
}

function renderDiscovery(payload) {
  const topWorkflows = [...payload.workflows]
    .sort((a, b) => Number(b.handoff_risk) - Number(a.handoff_risk))
    .slice(0, 6);

  const lanes = topWorkflows
    .map((workflow) => `
      <article class="lane">
        <div>
          <span>${workflow.stage}</span>
          <h3>${workflow.workflow_name}</h3>
          <p>${workflow.pain_point}</p>
        </div>
        <dl>
          <div><dt>Primary team</dt><dd>${workflow.primary_team}</dd></div>
          <div><dt>Handoff</dt><dd>${workflow.upstream_team} to ${workflow.downstream_team}</dd></div>
          <div><dt>Decision</dt><dd>${workflow.decision_point}</dd></div>
          <div><dt>Data dependency</dt><dd>${workflow.data_dependency}</dd></div>
        </dl>
        <footer>
          ${pill(workflow.divergence_type)}
          <meter min="0" max="100" value="${workflow.handoff_risk}"></meter>
          <b>${workflow.handoff_risk} risk</b>
        </footer>
      </article>
    `)
    .join("");

  byId("discovery").innerHTML = `
    <div class="section-heading">
      <div>
        <p class="eyebrow">Workflow discovery</p>
        <h2>Service blueprint evidence, ranked by handoff risk</h2>
      </div>
      ${card("Highest risk", payload.summary.highest_risk_workflow.workflow_name, payload.summary.highest_risk_workflow.pain_point)}
    </div>
    <div class="swimlane">${lanes}</div>
  `;
}

function renderRequirements(payload) {
  const rows = payload.requirements
    .slice(0, 12)
    .map((req) => `
      <tr>
        <td><b>${req.requirement_id}</b><span>${req.requirement_type}</span></td>
        <td>
          <strong>${req.title}</strong>
          <p>${req.user_story}</p>
        </td>
        <td>${req.primary_team}</td>
        <td>${req.acceptance_criteria_count}</td>
        <td>${pct(req.priority_score)}</td>
        <td>${pill(req.validation_status)}</td>
        <td><b>${req.recommended_decision}</b></td>
      </tr>
    `)
    .join("");

  const top = payload.summary.top_requirement;
  byId("requirements").innerHTML = `
    <div class="section-heading">
      <div>
        <p class="eyebrow">PRD traceability</p>
        <h2>Buildable requirements with acceptance evidence</h2>
      </div>
      ${card("Top backlog item", top.requirement_id, top.title)}
    </div>
    <div class="table-shell">
      <table>
        <thead>
          <tr>
            <th>Req</th>
            <th>User story</th>
            <th>Team</th>
            <th>AC</th>
            <th>Score</th>
            <th>Validation</th>
            <th>Decision</th>
          </tr>
        </thead>
        <tbody>${rows}</tbody>
      </table>
    </div>
  `;
}

function renderReadiness(payload) {
  const candidates = payload.data_ai.slice(0, 10);
  const rows = candidates
    .map((item) => `
      <article class="readiness-row">
        <div>
          <span>${item.requirement_id} / ${item.workflow_id}</span>
          <h3>${item.data_source}</h3>
          <p>${item.api_dependency}</p>
        </div>
        <dl>
          <div><dt>Taxonomy</dt><dd>${item.taxonomy_maturity}</dd></div>
          <div><dt>Input</dt><dd>${item.input_structure}</dd></div>
          <div><dt>Exceptions</dt><dd>${item.exception_rate}%</dd></div>
          <div><dt>Review</dt><dd>${item.human_review}</dd></div>
        </dl>
        <footer>
          <meter min="0" max="100" value="${item.automation_value}"></meter>
          <b>${pct(item.automation_value)}</b>
          ${pill(item.readiness_decision)}
        </footer>
      </article>
    `)
    .join("");

  byId("readiness").innerHTML = `
    <div class="section-heading">
      <div>
        <p class="eyebrow">Cross-workstream coordination</p>
        <h2>Data dependencies and automation suitability</h2>
      </div>
      ${card("AI-ready candidates", payload.summary.ai_candidate_count, "Only items with adequate structure, source quality, and human review guardrails qualify.")}
    </div>
    <div class="readiness-list">${rows}</div>
  `;
}

function renderAdoption(payload) {
  const rows = payload.adoption
    .map((feature) => `
      <article class="adoption-card">
        <header>
          <span>${feature.primary_team}</span>
          <h3>${feature.feature_name}</h3>
        </header>
        <div class="gauge" style="--score:${feature.adoption_health}">
          <strong>${pct(feature.adoption_health)}</strong>
          <span>health</span>
        </div>
        <dl>
          <div><dt>Usage</dt><dd>${pct(feature.weekly_active_usage)}</dd></div>
          <div><dt>Completion</dt><dd>${pct(feature.task_completion)}</dd></div>
          <div><dt>Friction</dt><dd>${feature.friction_events} events</dd></div>
          <div><dt>Reason</dt><dd>${feature.underutilization_reason}</dd></div>
        </dl>
        <p>${feature.recommended_action}</p>
      </article>
    `)
    .join("");

  byId("adoption").innerHTML = `
    <div class="section-heading">
      <div>
        <p class="eyebrow">Product analytics</p>
        <h2>Close the loop after portal features ship</h2>
      </div>
      ${card("Lowest adoption", payload.summary.weakest_adoption.feature_name, payload.summary.weakest_adoption.recommended_action)}
    </div>
    <div class="adoption-grid">${rows}</div>
  `;
}

function renderMetrics(payload) {
  byId("readyCount").textContent = payload.summary.build_next_count;
  byId("workflowCount").textContent = payload.summary.workflow_count;
  byId("requirementCount").textContent = payload.summary.requirement_count;
  byId("validatedCount").textContent = payload.summary.validated_requirements;
  byId("aiCount").textContent = payload.summary.ai_candidate_count;
}

function setupTabs() {
  document.querySelectorAll("[data-view]").forEach((button) => {
    button.addEventListener("click", () => {
      const view = button.dataset.view;
      document.querySelectorAll("[data-view]").forEach((item) => item.classList.toggle("active", item === button));
      document.querySelectorAll(".view").forEach((section) => section.classList.toggle("active", section.id === view));
    });
  });
}

async function init() {
  setupTabs();
  const response = await fetch("analysis/outputs/app_payload.json");
  state.payload = await response.json();
  renderMetrics(state.payload);
  renderDiscovery(state.payload);
  renderRequirements(state.payload);
  renderReadiness(state.payload);
  renderAdoption(state.payload);
}

init().catch((error) => {
  document.body.innerHTML = `<main class="app-shell"><h1>Unable to load artifact data</h1><p>${error.message}</p></main>`;
});
