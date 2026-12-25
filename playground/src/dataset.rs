
pub(crate) const FEATURES: u32 = 32;
const MAX_FEATURE: u32 = 255;

/// A candidate stores a coarse per-feature ceiling and a seed for its features.
/// The generator streams features so a search can skip generating and scoring them.
#[derive(Clone, Copy, Debug)]
pub(crate) struct Candidate {
    ceiling: u32,
    feature_seed: u32,
}

impl Candidate {
    pub(crate) fn score(self) -> u32 {
        let mut generator = Generator(self.feature_seed);
        (0..FEATURES)
            .map(|_| generator.next() % (self.ceiling + 1))
            .sum()
    }

    /// Interpolate between the global and per-candidate ceilings, rounding up.
    /// Each feature is at most the candidate ceiling, so loosening it is safe.
    pub(crate) fn upper_bound(self, tightness: u32) -> u32 {
        let slack = ((MAX_FEATURE - self.ceiling) * (100 - tightness)).div_ceil(100);
        FEATURES * (self.ceiling + slack)
    }
}

#[derive(Clone, Copy, Debug)]
pub enum Distribution {
    Spread,
    MostlyLow,
    Clustered,
}

pub(crate) fn generate(size: u32, seed: u32, distribution: Distribution) -> Vec<Candidate> {
    let mut generator = Generator(seed);
    (0..size)
        .map(|_| {
            let raw = generator.next() >> 24;
            let ceiling = match distribution {
                Distribution::Spread => raw,
                Distribution::MostlyLow => raw * raw / MAX_FEATURE,
                Distribution::Clustered => 210 + raw % 9,
            };
            Candidate { ceiling, feature_seed: generator.next() }
        })
        .collect()
}

/// A deterministic integer generator for synthetic inputs.
struct Generator(u32);

impl Generator {
    fn next(&mut self) -> u32 {
        self.0 = self.0.wrapping_mul(1_664_525).wrapping_add(1_013_904_223);
        self.0 ^ (self.0 >> 16)
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn bounds_are_safe_and_tighten_monotonically() {
        for distribution in [Distribution::Spread, Distribution::MostlyLow, Distribution::Clustered] {
            for candidate in generate(1024, 90, distribution) {
                let score = candidate.score();
                let mut previous = u32::MAX;
                for tightness in 0..=100 {
                    let bound = candidate.upper_bound(tightness);
                    assert!(score <= bound && bound <= previous);
                    previous = bound;
                }
            }
        }
    }

    #[test]
    fn zero_ceiling_produces_a_zero_score_and_tight_bound() {
        let candidate = Candidate { ceiling: 0, feature_seed: 4 };
        assert_eq!(candidate.score(), 0);
        assert_eq!(candidate.upper_bound(100), 0);
        assert_eq!(candidate.upper_bound(0), FEATURES * MAX_FEATURE);
    }
}
