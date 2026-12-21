"""Illustrative classroom model, NOT author-provided implementation of tyaf003."""
from dataclasses import dataclass, replace
import numpy as np


@dataclass(frozen=True)
class Scenario:
    name: str
    annual_probability: float
    mean_impact: float = 100_000.0
    impact_sigma: float = 0.8
    effectiveness: float = 0.7
    intervention_cost: float = 15_000.0
    annual_discount: float = 0.08
    delay_months: int = 12
    horizon_months: int = 24

    def validate(self):
        assert 0 <= self.annual_probability < 1, 'annual_probability must be in [0, 1)'
        assert 0 <= self.effectiveness <= 1, 'effectiveness must be in [0, 1]'
        assert self.mean_impact > 0
        assert self.impact_sigma >= 0
        assert self.intervention_cost >= 0
        assert self.annual_discount >= 0
        assert 0 < self.delay_months < self.horizon_months


def monthly_probability(s: Scenario) -> float:
    return 1 - (1 - s.annual_probability) ** (1 / 12)


def discount_factor(month: int, rate: float, method: str = 'exponential') -> float:
    years = month / 12
    if method == 'exponential':
        return (1 + rate) ** (-years)
    if method == 'hyperbolic':
        return 1 / (1 + rate * years)
    raise ValueError(f'Unknown discount method: {method}')


def exact_expected_components(s: Scenario, action: str, method: str = 'exponential'):
    """Analytical check under declared independent Bernoulli/lognormal model."""
    s.validate()
    if action not in ('NOW', 'DELAY'):
        raise ValueError(action)
    invest_month = 0 if action == 'NOW' else s.delay_months
    invest = s.intervention_cost * discount_factor(invest_month, s.annual_discount, method)
    p = monthly_probability(s)
    breach = sum(p * s.mean_impact * (1-s.effectiveness if m >= invest_month else 1) *
                 discount_factor(m, s.annual_discount, method)
                 for m in range(s.horizon_months))
    return float(invest), float(breach)


def exact_expected_total(s: Scenario, action: str, method: str = 'exponential') -> float:
    investment, breach_loss = exact_expected_components(s, action, method)
    return investment + breach_loss


def simulate_actors(s: Scenario, n: int, seed: int, method: str = 'exponential'):
    """One synthetic actor is a Bernoulli attack process; manager chooses NOW/DELAY.

    Both policies use the same random attack attempts, loss severity, and prevention
    draws (common random numbers): this improves paired policy comparisons.
    """
    s.validate()
    if n < 1:
        raise ValueError('n must be >= 1')
    rng = np.random.default_rng(seed)
    attacks = rng.random((n, s.horizon_months)) < monthly_probability(s)
    prevented = rng.random((n, s.horizon_months)) < s.effectiveness
    mu = np.log(s.mean_impact) - 0.5 * s.impact_sigma**2
    impact = rng.lognormal(mu, s.impact_sigma, (n, s.horizon_months))
    factor = np.array([discount_factor(m, s.annual_discount, method)
                       for m in range(s.horizon_months)])
    t = np.arange(s.horizon_months)
    out = {}
    for action, start in [('NOW', 0), ('DELAY', s.delay_months)]:
        active = (t >= start)[None, :]
        realized = attacks & ~(active & prevented)
        loss = (realized * impact * factor[None, :]).sum(axis=1)
        investment = s.intervention_cost * discount_factor(start, s.annual_discount, method)
        out[action] = {
            'total': loss + investment,
            'breach_loss': loss,
            'investment': investment,
            'incidents': realized.sum(axis=1),
        }
    return out


def choose_model(s: Scenario, n: int, seed: int, method: str = 'exponential'):
    sim = simulate_actors(s, n, seed, method)
    means = {a: float(sim[a]['total'].mean()) for a in ('NOW', 'DELAY')}
    selected = min(means, key=means.get)
    # Paired CI of cost difference, DELAY - NOW; positive -> NOW cheaper.
    d = sim['DELAY']['total'] - sim['NOW']['total']
    gap = float(np.mean(d))
    standard_error = float(np.std(d, ddof=1) / np.sqrt(n)) if n > 1 else float('nan')
    return selected, means, gap, standard_error


def scenarios():
    return [
        Scenario('Low risk', 0.005),
        Scenario('Medium risk', 0.03),
        Scenario('High risk', 0.25),
    ]
