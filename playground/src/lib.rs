
mod dataset;
mod search;

pub use dataset::Distribution;
pub use search::{Algorithm, Hit, SearchResult, Stats};

#[cfg(target_arch = "wasm32")]
use wasm_bindgen::prelude::*;

/// A reproducible synthetic dataset shared by all algorithms in a comparison.
#[cfg_attr(target_arch = "wasm32", wasm_bindgen)]
pub struct Dataset {
    candidates: Vec<dataset::Candidate>,
}

impl Dataset {
    pub fn generate(size: u32, seed: u32, distribution: Distribution) -> Self {
        Self { candidates: dataset::generate(size, seed, distribution) }
    }

    pub fn run(&self, k: usize, algorithm: Algorithm, tightness: u32) -> SearchResult {
        search::run(&self.candidates, k.min(self.candidates.len()), algorithm, tightness.min(100))
    }
}

#[cfg(target_arch = "wasm32")]
#[wasm_bindgen]
impl Dataset {
    #[wasm_bindgen(constructor)]
    pub fn new(size: u32, seed: u32, distribution: u32) -> Result<Dataset, JsValue> {
        if !(1..=1_000_000).contains(&size) {
            return Err(JsValue::from_str("Dataset size must be between 1 and 1,000,000."));
        }
        let distribution = match distribution {
            0 => Distribution::Spread,
            1 => Distribution::MostlyLow,
            2 => Distribution::Clustered,
            _ => return Err(JsValue::from_str("Unknown score distribution.")),
        };
        Ok(Self::generate(size, seed, distribution))
    }

    /// Encode four counters followed by candidate-ID / score pairs.
    pub fn search(&self, k: u32, algorithm: u32, tightness: u32) -> Result<Vec<u32>, JsValue> {
        if !(1..=100).contains(&k) || tightness > 100 {
            return Err(JsValue::from_str("K or bound tightness is outside the supported range."));
        }
        let algorithm = match algorithm {
            0 => Algorithm::Exhaustive,
            1 => Algorithm::Heap,
            2 => Algorithm::Prune,
            _ => return Err(JsValue::from_str("Unknown search algorithm.")),
        };
        let result = self.run(k as usize, algorithm, tightness);
        let stats = result.stats;
        let mut words = Vec::with_capacity(4 + result.hits.len() * 2);
        words.extend([stats.examined, stats.scored, stats.pruned, stats.peak_heap]);
        for hit in result.hits {
            words.extend([hit.id, hit.score]);
        }
        Ok(words)
    }
}
