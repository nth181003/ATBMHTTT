import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
import numpy as np
import pytest
from dataclasses import replace
from model import Scenario, discount_factor, exact_expected_total, simulate_actors


def test_discount():
    assert discount_factor(0, .08) == 1
    assert 0 < discount_factor(12,.08) < 1
    assert discount_factor(12,.08,'hyperbolic') > 0
    with pytest.raises(ValueError):
        discount_factor(12,.08,'unknown')


def test_repeatable():
    s = Scenario('t', .2)
    x = simulate_actors(s, 50, 5)
    y = simulate_actors(s, 50, 5)
    np.testing.assert_array_equal(x['NOW']['total'],y['NOW']['total'])


def test_full_effectiveness_now_is_no_breach_loss():
    s = Scenario('t', .3, effectiveness=1.0)
    v = simulate_actors(s, 50, 3)
    assert np.all(v['NOW']['breach_loss']==0)


def test_low_to_high_risk_increases_expected_cost():
    lo, hi = Scenario('lo',.001),Scenario('hi',.5)
    assert exact_expected_total(lo,'NOW') < exact_expected_total(hi,'NOW')


def test_invalid_probability():
    with pytest.raises(AssertionError):
        simulate_actors(Scenario('bad',1.2), 2, 1)


def test_bad_sample_count():
    with pytest.raises(ValueError):
        simulate_actors(Scenario('bad',.2), 0, 1)


def test_analytic_matches_large_mc():
    s = Scenario('test', .2)
    x = simulate_actors(s, 40000, 7)
    for a in ('NOW','DELAY'):
        assert abs(np.mean(x[a]['total'])-exact_expected_total(s,a)) < 900
