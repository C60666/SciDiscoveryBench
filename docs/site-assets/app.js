"use strict";

const benchmark = window.BENCHMARK;
const modelNames = {
  GPT: "GPT-6.2 Sol",
  Gemini: "Gemini 4 Neon",
  Sonnet: "Claude Sonnet 5.5",
  DeepSeek: "DeepSeek V4.1 Flash",
  Qwen: "Qwen3.6-27B"
};
const scoreNames = ["Overall ↑", "Novelty ↑", "Feasibility ↑", "Value ↑", "Risk ↓"];
const disciplineNames = ["CS", "Math", "Physics", "Chemistry"];
const byId = id => document.getElementById(id);
const score = value => value.toFixed(3);

function makeTable(target, headings, rows, rowHeader) {
  const table = document.createElement("table");
  const head = table.createTHead().insertRow();
  headings.forEach((label, index) => {
    const cell = document.createElement("th");
    cell.scope = "col";
    cell.textContent = label;
    if (index === rowHeader) cell.className = "text";
    head.append(cell);
  });
  const body = table.createTBody();
  for (const values of rows) {
    const row = body.insertRow();
    values.forEach((value, index) => {
      const cell = document.createElement(index === rowHeader ? "th" : "td");
      if (index === rowHeader) cell.scope = "row";
      cell.textContent = value.text ?? value;
      if (value.best) cell.classList.add("best");
      if (value.heat !== undefined) {
        cell.classList.add("heat");
        cell.style.background = `hsl(157 35% ${100 - value.heat * 4.5}%)`;
      }
      row.append(cell);
    });
  }
  byId(target).replaceChildren(table);
}

function highlighted(values, best) {
  return values.map((value, index) => ({ text: score(value), best: score(value) === score(best[index]) }));
}

function bestScores(vectors) {
  return scoreNames.map((_, index) => {
    const values = vectors.map(values => values[index]);
    return index === 4 ? Math.min(...values) : Math.max(...values);
  });
}

function renderReviewChart() {
  const names = { Novelty: "Novelty", Feasibility: "Feasibility", Value: "Scientific value", Risk: "Research risk", Total: "Overall" };
  byId("review-criterion-count").textContent = benchmark.reviewCoverage.items.toLocaleString("en-US");
  byId("review-total-count").textContent = benchmark.reviewCoverage.totals;
  const rows = benchmark.review.map(([key, earlier, current]) => {
    const change = current - earlier;
    const signedChange = `${change > 0 ? "+" : ""}${change.toFixed(1)} pp`;
    return `<tr><th scope="row">${names[key]}</th>
      <td class="review-scale-cell" aria-hidden="true"><span class="review-scale" style="--earlier:${earlier}%; --current:${current}%">
        <span class="review-scale-fill"></span><span class="review-scale-mark"></span></span></td>
      <td>${earlier.toFixed(1)}%</td><td>${current.toFixed(1)}%</td><td class="review-change">${signedChange}</td></tr>`;
  }).join("");
  byId("review-chart").innerHTML = `<table class="review-table" aria-labelledby="review-chart-title">
    <colgroup><col class="review-dimension-col"><col class="review-scale-col"><col class="review-score-col">
      <col class="review-score-col"><col class="review-change-col"></colgroup>
    <thead><tr><th scope="col">Dimension</th><th class="review-scale-cell" aria-hidden="true"></th>
      <th scope="col">Earlier<br>No retrieval</th><th scope="col">With retrieval</th>
      <th scope="col" title="Change in percentage points, calculated before rounding">Change</th></tr></thead>
    <tbody>${rows}</tbody></table>`;
}

const generators = Object.entries(benchmark.models).sort((a, b) => b[1].mean[0] - a[1].mean[0]);
const generatorBest = bestScores(generators.map(([, entry]) => entry.mean));
makeTable("generator-table", ["Generator", ...scoreNames],
  generators.map(([name, entry]) => [modelNames[name], ...highlighted(entry.mean.slice(0, 5), generatorBest)]), 0);
makeTable("discipline-table", ["Generator", ...disciplineNames],
  generators.map(([name, entry]) => [modelNames[name], ...entry.byDomain.map(score)]), 0);
renderReviewChart();
