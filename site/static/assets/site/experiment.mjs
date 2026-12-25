
export const algorithms = ["Exhaustive sort", "Fixed-size heap", "Exact pruning"];

function measure(dataset, algorithm, k, tightness) {
  const start = performance.now();
  const words = dataset.search(k, algorithm, tightness);
  const elapsed = performance.now() - start;
  const [examined, scored, pruned, peakHeap] = words;
  const hits = [];
  for (let i = 4; i < words.length; i += 2) {
    hits.push({ id: words[i], score: words[i + 1] });
  }
  return {
    algorithm: algorithms[algorithm], elapsed, examined, scored, pruned, peakHeap, hits,
  };
}

export function runExperiment(Dataset, { size, seed, distribution, algorithm, k, tightness }) {
  const dataset = new Dataset(size, seed, distribution);
  try {
    const baseline = measure(dataset, 0, k, tightness);
    baseline.exact = true;
    const selected = algorithm === "all" ? [0, 1, 2] : [algorithm];
    return selected.map((choice) => {
      if (choice === 0) return baseline;
      const result = measure(dataset, choice, k, tightness);
      result.exact = result.hits.length === baseline.hits.length
        && result.hits.every((hit, i) => {
          const reference = baseline.hits[i];
          return hit.id === reference.id && hit.score === reference.score;
        });
      return result;
    });
  } finally {
    dataset.free();
  }
}
