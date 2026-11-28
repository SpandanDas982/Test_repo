"""Unit tests for taskcalc."""

import pytest

from taskcalc.calculator import compute_stats, evaluate_rpn, normalize_series


def test_compute_stats_basic() -> None:
    stats = compute_stats([2, 4, 4, 4, 5, 5, 7, 9])
    assert stats.count == 8
    assert stats.total == 40.0
    assert stats.mean == 5.0
    assert stats.minimum == 2.0
    assert stats.maximum == 9.0
    assert stats.stddev == pytest.approx(2.0)


def test_compute_stats_empty_raises() -> None:
    with pytest.raises(ValueError):
        compute_stats([])


def test_normalize_series() -> None:
    assert normalize_series([10, 20, 30]) == pytest.approx([0.0, 0.5, 1.0])
    assert normalize_series([5, 5, 5]) == [0.0, 0.0, 0.0]
    assert normalize_series([]) == []


def test_evaluate_rpn() -> None:
    assert evaluate_rpn("3 4 + 2 *") == 14.0
    assert evaluate_rpn("10 2 / 3 -") == 2.0


def test_evaluate_rpn_errors() -> None:
    with pytest.raises(ZeroDivisionError):
        evaluate_rpn("4 0 /")
    with pytest.raises(ValueError):
        evaluate_rpn("1 +")
    with pytest.raises(ValueError):
        evaluate_rpn("")
