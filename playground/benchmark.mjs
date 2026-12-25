
// Run the same WebAssembly engine used in the browser, under Node.js.
import { readFile } from "node:fs/promises";
import initialize, { Dataset } from "./pkg/workbench_search.js";
import { runExperiment } from "../site/static/assets/site/experiment.mjs";

const wasm = await readFile(new URL("./pkg/workbench_search_bg.wasm", import.meta.url));
await initialize({ module_or_path: wasm });

for (const distribution of [0, 2]) {
  for (const tightness of [100, 0]) {
    const input = { size: 100_000, k: 5, seed: 42, distribution, tightness, algorithm: "all" };
    const runs = Array.from({ length: 7 }, () => runExperiment(Dataset, input)).slice(2);
    const summary = runs[0].map(({ hits, ...result }, i) => {
      if (runs.some((run) => !run[i].exact)) throw new Error("Search result differs from baseline.");
      const timings = runs.map((run) => run[i].elapsed).sort((left, right) => left - right);
      return { ...result, elapsed: Number(timings[2].toFixed(3)) };
    });
    console.log(JSON.stringify({ input, runs: 5, medianMilliseconds: summary }));
  }
}
