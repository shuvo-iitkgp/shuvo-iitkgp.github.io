
use std::cmp::{Ordering, Reverse};
use std::collections::BinaryHeap;

use crate::dataset::Candidate;

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Algorithm {
    Exhaustive,
    Heap,
    Prune,
}

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct Hit {
    pub id: u32,
    pub score: u32,
}

impl Ord for Hit {
    fn cmp(&self, other: &Self) -> Ordering {
        self.score.cmp(&other.score).then_with(|| other.id.cmp(&self.id))
    }
}

impl PartialOrd for Hit {
    fn partial_cmp(&self, other: &Self) -> Option<Ordering> {
        Some(self.cmp(other))
    }
}

#[derive(Debug, Default, PartialEq, Eq)]
pub struct Stats {
    pub examined: u32,
    pub scored: u32,
    pub pruned: u32,
    pub peak_heap: u32,
}

#[derive(Debug)]
pub struct SearchResult {
    pub hits: Vec<Hit>,
    pub stats: Stats,
}

pub(crate) fn run(
    data: &[Candidate],
    k: usize,
    algorithm: Algorithm,
    tightness: u32,
) -> SearchResult {
    if k == 0 {
        return SearchResult { hits: Vec::new(), stats: Stats::default() };
    }
    match algorithm {
        Algorithm::Exhaustive => exhaustive(data, k),
        Algorithm::Heap | Algorithm::Prune => heap_top_k(data, k, algorithm, tightness),
    }
}

fn exhaustive(data: &[Candidate], k: usize) -> SearchResult {
    let mut hits: Vec<_> = data.iter().enumerate()
        .map(|(id, item)| Hit { id: id as u32, score: item.score() })
        .collect();
    hits.sort_unstable_by(|left, right| right.cmp(left));
    hits.truncate(k);
    SearchResult {
        hits,
        stats: Stats { examined: data.len() as u32, scored: data.len() as u32, ..Stats::default() },
    }
}

fn heap_top_k(data: &[Candidate], k: usize, algorithm: Algorithm, tightness: u32) -> SearchResult {
    // Reverse ordering exposes the worst kept result at the root.
    let mut heap = BinaryHeap::with_capacity(k);
    let mut stats = Stats::default();

    for (id, item) in data.iter().enumerate() {
        let id = id as u32;
        stats.examined += 1;
        if heap.len() < k {
            stats.scored += 1;
            heap.push(Reverse(Hit { id, score: item.score() }));
            stats.peak_heap = heap.len() as u32;
            continue;
        }

        // Use the same ordering for the optimistic candidate and the actual result.
        // A bound equal to the threshold can win only if the candidate wins the ID tie.
        let mut worst = heap.peek_mut().expect("a full nonempty heap");
        if algorithm == Algorithm::Prune {
            let optimistic = Hit { id, score: item.upper_bound(tightness) };
            if optimistic <= worst.0 {
                stats.pruned += 1;
                continue;
            }
        }

        stats.scored += 1;
        let hit = Hit { id, score: item.score() };
        if hit > worst.0 {
            *worst = Reverse(hit);
        }
    }

    let mut hits: Vec<_> = heap.into_iter().map(|entry| entry.0).collect();
    hits.sort_unstable_by(|left, right| right.cmp(left));
    SearchResult { hits, stats }
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::{Dataset, Distribution};

    #[test]
    fn optimized_algorithms_match_exhaustive_across_inputs() {
        for seed in [0, 1, 13, 42, 2027, u32::MAX] {
            for distribution in [Distribution::Spread, Distribution::MostlyLow, Distribution::Clustered] {
                for size in [0, 1, 3, 32, 257, 2048] {
                    let dataset = Dataset::generate(size, seed, distribution);
                    for k in [0, 1, 2, 5, 35, size as usize, size as usize + 10] {
                        let expected = dataset.run(k, Algorithm::Exhaustive, 100);
                        let heap = dataset.run(k, Algorithm::Heap, 100);
                        assert_eq!(heap.hits, expected.hits);
                        assert_eq!(heap.stats, Stats {
                            peak_heap: k.min(size as usize) as u32, ..expected.stats
                        });
                        for tightness in [0, 1, 35, 65, 99, 100] {
                            let actual = dataset.run(k, Algorithm::Prune, tightness);
                            assert_eq!(actual.hits, expected.hits);
                            assert_eq!(actual.stats.examined, expected.stats.examined);
                            assert_eq!(actual.stats.scored + actual.stats.pruned, actual.stats.examined);
                            assert_eq!(actual.stats.peak_heap, heap.stats.peak_heap);
                        }
                    }
                }
            }
        }
    }

    #[test]
    fn equal_scores_keep_lower_candidate_ids() {
        let earlier = Hit { id: 4, score: 100 };
        let later = Hit { id: 7, score: 100 };
        assert!(earlier > later);
        let data = Dataset::generate(15_000, 42, Distribution::Clustered);
        let expected = data.run(1000, Algorithm::Exhaustive, 100);
        assert!(expected.hits.windows(2).any(|pair| pair[0].score == pair[1].score));
        assert!(expected.hits.windows(2).all(|pair| pair[0] > pair[1]));
        assert_eq!(data.run(1000, Algorithm::Prune, 100).hits, expected.hits);
    }

    #[test]
    fn tight_bounds_skip_work_on_spread_scores() {
        let data = Dataset::generate(2000, 42, Distribution::Spread);
        let tight = data.run(5, Algorithm::Prune, 100);
        let loose = data.run(5, Algorithm::Prune, 0);
        assert!(tight.stats.pruned > 0);
        assert_eq!(loose.stats.pruned, 0);
        assert_eq!(tight.hits, loose.hits);
    }
}
