
import { runExperiment } from "./experiment.mjs";

let ready;

async function loadEngine() {
  const { default: initialize, Dataset } = await import("./wasm/workbench_search.js");
  await initialize();
  return Dataset;
}

self.onmessage = async ({ data }) => {
  try {
    // Set up the runtime once, before measurements begin.
    ready ??= loadEngine();
    const Dataset = await ready;
    self.postMessage({ results: runExperiment(Dataset, data) });
  } catch {
    self.postMessage({ error: true });
  }
};
