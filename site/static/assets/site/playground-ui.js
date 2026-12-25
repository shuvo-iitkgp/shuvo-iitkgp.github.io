
const form = document.querySelector("#search-form");
const controls = document.querySelector("#controls");
const status = document.querySelector("#run-status");
const fallback = document.querySelector("#fallback");
const resultsSection = document.querySelector("#run-results");
const count = Intl.NumberFormat("en-US");
let worker;

controls.disabled = false;

function reportFailure() {
  worker?.terminate();
  worker = undefined;
  controls.disabled = false;
  fallback.hidden = false;
  status.textContent = "The search engine is unavailable.";
}

function displayResults({ data }) {
  if (data.error) {
    reportFailure();
    return;
  }
  const { results } = data;
  const metrics = document.querySelector("#metrics");
  const rankings = document.querySelector("#top-results");
  const scoreBars = document.querySelector("#score-bars");
  metrics.replaceChildren();
  rankings.replaceChildren();
  scoreBars.replaceChildren();

  for (const result of results) {
    const row = metrics.insertRow();
    const label = document.createElement("th");
    label.scope = "row";
    label.textContent = result.algorithm;
    row.append(label);
    const timing = result.elapsed < 0.01 ? "< 0.01" : result.elapsed.toFixed(2);
    for (const value of [timing, count.format(result.examined), count.format(result.scored),
      count.format(result.pruned), count.format(result.peakHeap), result.exact ? "Yes" : "No"]) {
      row.insertCell().textContent = value;
    }

    const bar = document.createElement("div");
    const name = document.createElement("span");
    const track = document.createElement("div");
    const fill = document.createElement("div");
    bar.className = "score-bar";
    name.textContent = result.algorithm + " full scores";
    track.className = "score-track";
    fill.className = "score-fill";
    fill.style.width = result.scored / result.examined * 100 + "%";
    track.append(fill);
    bar.append(name, track);
    scoreBars.append(bar);
  }

  const displayed = results.find((result) => !result.exact) ?? results.at(-1);
  document.querySelector("#rank-title").textContent = "Returned results · " + displayed.algorithm;
  for (const { id, score } of displayed.hits) {
    const item = document.createElement("li");
    item.textContent = "Candidate " + count.format(id) + " · score " + count.format(score);
    rankings.append(item);
  }

  document.querySelector("#timing-note").textContent =
    "Each row shows one timed search. Full scores and safely pruned candidates add up to candidates checked.";
  resultsSection.hidden = false;
  controls.disabled = false;
  status.textContent = results.every((result) => result.exact)
    ? "Finished. All displayed results match the exhaustive search."
    : "Finished. At least one result differs from the exhaustive search.";
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  if (!("Worker" in window) || !("WebAssembly" in window) || form.dataset.wasm !== "true") {
    reportFailure();
    return;
  }

  const input = new FormData(form);
  const options = Object.fromEntries(
    Array.from(input, ([name, value]) => [name, value === "all" ? value : Number(value)]),
  );
  controls.disabled = true;
  fallback.hidden = true;
  resultsSection.hidden = true;
  status.textContent = "Running the search…";

  try {
    if (!worker) {
      worker = new Worker(new URL("./playground-worker.js", import.meta.url), { type: "module" });
      worker.onmessage = displayResults;
      worker.onerror = reportFailure;
    }
    worker.postMessage(options);
  } catch {
    reportFailure();
  }
});
