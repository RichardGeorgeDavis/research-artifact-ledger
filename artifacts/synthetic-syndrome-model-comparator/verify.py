"""Refit and score the frozen synthetic observations using only Python 3.10+."""
from dataclasses import dataclass
from functools import cache
from hashlib import sha256
from math import comb, isclose, log, prod, sqrt
from pathlib import Path
from statistics import mean, stdev
import json


HERE = Path(__file__).resolve().parent
RAW = HERE / "records.json"
RESULT = HERE / "expected.json"
def require(condition, detail=None):
    if not condition:
        raise ValueError(f"Frozen comparison check failed: {detail}")


SCALE = 200
POINTS = range(101)
DENOMINATOR = SCALE**4
FIT_TOLERANCE = 1e-9
RESULT_TOLERANCE = 1e-12


@dataclass(frozen=True)
class Point:
    row: int
    column: int
    weights: tuple[int, ...]
    log_weights: tuple[float, ...]
    zero_mask: int

    @classmethod
    def at(cls, row, column):
        ordinary = tuple(
            comb(3, k) * row**k * (SCALE - row)**(3 - k)
            for k in range(4)
        )
        weights = tuple(
            (SCALE - column) * a + column * b
            for a, b in zip(ordinary, reversed(ordinary))
        )
        require(sum(weights) == DENOMINATOR)
        zero_mask = sum(1 << k for k, weight in enumerate(weights) if weight == 0)
        log_weights = tuple(log(weight) if weight else 0.0 for weight in weights)
        return cls(row, column, weights, log_weights, zero_mask)

    @property
    def probabilities(self):
        return tuple(weight / DENOMINATOR for weight in self.weights)

    def exact_likelihood_numerator(self, counts):
        return prod(weight**count for weight, count in zip(self.weights, counts))


MIXTURE_GRID = tuple(Point.at(e, g) for e in POINTS for g in POINTS)
INDEPENDENT_GRID = tuple(MIXTURE_GRID[e * len(POINTS)] for e in POINTS)


@cache
def fit(counts, model):
    grid = MIXTURE_GRID if model == "mixture" else INDEPENDENT_GRID
    observed = sum(1 << k for k, count in enumerate(counts) if count)
    a, b, c, d = counts
    near_best = []
    top_log = float("-inf")
    for point in grid:
        if point.zero_mask & observed:
            continue
        w, x, y, z = point.log_weights
        score = a*w + b*x + c*y + d*z
        if score >= top_log - FIT_TOLERANCE:
            near_best.append((score, point))
            top_log = max(top_log, score)
    nearest = [point for score, point in near_best if score >= top_log - FIT_TOLERANCE]
    if len(nearest) == 1:
        return nearest[0], False
    # All candidates have the same denominator. Exact integer comparison
    # resolves near-ties and retains the first enumerated point on a true tie.
    ratios = [point.exact_likelihood_numerator(counts) for point in nearest]
    maximum = max(ratios)
    return nearest[ratios.index(maximum)], ratios.count(maximum) > 1


def brier(probabilities, test):
    loss_by_outcome = [
        sum((value - (k == observed))**2 for k, value in enumerate(probabilities))
        for observed in range(4)
    ]
    return sum(loss * count for loss, count in zip(loss_by_outcome, test)) / sum(test)


def check(result, expected):
    require(isclose(result, expected, rel_tol=0, abs_tol=RESULT_TOLERANCE), (result, expected))


def disposition(point, original, train):
    if point == original:
        return "same_id"
    if point.weights == original.weights:
        return "same_forecast"
    if point.exact_likelihood_numerator(train) == original.exact_likelihood_numerator(train):
        return "different_forecast_exact_tie"
    return "different_fit"


def main():
    raw = RAW.read_bytes()
    original = json.loads(RESULT.read_text())
    observations = json.loads(raw)
    require(sha256(raw).hexdigest() == original["raw_records_sha256"])
    methods = ("mixture", "independent", "categorical")
    require(original["seed"] == 20261016)
    frozen_sources = {
        "mixture": Point.at(20, 4).probabilities,
        "independent": Point.at(20, 0).probabilities,
        "weak_identification": Point.at(90, 60).probabilities,
        "misspecified": (0.65, 0.10, 0.15, 0.10),
    }
    require(set(observations) == set(frozen_sources))
    require([record["name"] for record in original["regimes"]] == list(frozen_sources))
    summary = {"raw_records_sha256": original["raw_records_sha256"], "regimes": []}
    for record in original["regimes"]:
        regime = observations[record["name"]]
        frozen_source = frozen_sources[record["name"]]
        for actual, saved in zip(frozen_source, record["source"], strict=True):
            check(actual, saved)
        pairs = zip(
            regime["train"], regime["test"], regime["mixture_grid_ids"],
            regime["independent_grid_ids"], strict=True,
        )
        losses = {model: [] for model in methods}
        source_errors = {model: [] for model in methods}
        fit_agreement = {
            model: dict.fromkeys(("same_id", "same_forecast", "different_forecast_exact_tie", "different_fit"), 0)
            for model in methods[:2]
        }
        exact_ties = dict.fromkeys(methods[:2], 0)
        rows, columns = [], []
        for train, test, mix_id, ind_id in pairs:
            require(len(train) == len(test) == 4)
            require(min(train + test) >= 0)
            require(sum(train) == original["train_n"] == 1000)
            require(sum(test) == original["test_n"] == 1000)
            train = tuple(train)
            mix, mix_tied = fit(train, "mixture")
            ind, ind_tied = fit(train, "independent")
            fit_agreement["mixture"][disposition(mix, MIXTURE_GRID[mix_id], train)] += 1
            fit_agreement["independent"][disposition(ind, INDEPENDENT_GRID[ind_id], train)] += 1
            exact_ties["mixture"] += mix_tied
            exact_ties["independent"] += ind_tied
            rows.append(mix.row / SCALE)
            columns.append(mix.column / SCALE)
            forecasts = {
                "mixture": mix.probabilities,
                "independent": ind.probabilities,
                "categorical": tuple(count / sum(train) for count in train),
            }
            for method, prediction in forecasts.items():
                losses[method].append(brier(prediction, test))
                squared_error = sum((p - q)**2 for p, q in zip(prediction, frozen_source))
                source_errors[method].append(squared_error)
        total = original["repeats"]
        require(total == len(rows) == 500)
        mean_loss = {method: mean(values) for method, values in losses.items()}
        for method in methods:
            check(mean_loss[method], record["mean_test_brier"][method])
            check(mean(source_errors[method]), record["mean_source_squared_error"][method])
        comparisons = {}
        for comparator in methods[1:]:
            differences = [a - b for a, b in zip(losses["mixture"], losses[comparator])]
            win = sum(value < -RESULT_TOLERANCE for value in differences)
            loss = sum(value > RESULT_TOLERANCE for value in differences)
            statistics = {
                "mean_mixture_minus_baseline_brier": mean(differences),
                "paired_mc_se": stdev(differences) / sqrt(total),
                "mixture_wins": win,
                "ties": total - win - loss,
                "baseline_wins": loss,
            }
            for key, value in statistics.items():
                check(value, record["comparisons"][comparator][key])
            comparisons[comparator] = statistics
        parameters = [mean(rows), mean(columns)]
        for actual, saved in zip(parameters, record["mean_fitted_mixture_e_g"], strict=True):
            check(actual, saved)
        summary["regimes"].append({
            "name": record["name"],
            "pairs": total,
            "fit_agreement": fit_agreement,
            "exact_fit_ties": exact_ties,
            "mean_test_brier": mean_loss,
            "mean_source_squared_error": {method: mean(series) for method, series in source_errors.items()},
            "mean_fitted_mixture_e_g": parameters,
            "saved_mean_fitted_mixture_e_g": record["mean_fitted_mixture_e_g"],
            "comparisons": comparisons,
        })
    for regime in summary["regimes"]:
        for model in regime["fit_agreement"].values():
            require(model["different_fit"] == model["different_forecast_exact_tie"] == 0, regime)
    summary["status"] = "COMPLETE"
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
