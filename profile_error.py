"""Decompose optical profile error without refitting. Run after run.py (stdlib)."""
from csv import DictReader, writer
from pathlib import Path
from math import isclose, sqrt
from statistics import mean

root = Path(__file__).resolve().parent / "results"


def read(name):
    with (root / name).open(encoding="utf-8-sig") as f:
        return list(DictReader(f))


def profile(rows, width):
    band = {int(r["center_um"]): r for r in rows if int(r["mask_um"]) == width}
    assert sorted(band) == list(range(-16, 17, 4))
    y = {x: 700 * float(r["median_R"]) for x, r in band.items()}
    fit = {x: 700 * float(r["prediction_R"]) for x, r in band.items()}
    # Orthogonal terms: constant, zero-mean even component and odd component.
    assert all(isclose(fit[x], fit[-x]) for x in y)
    err = {x: y[x] - fit[x] for x in y}
    bias = mean(err.values())
    shape = mean(((err[x] + err[-x]) / 2 - bias)**2 for x in y)
    odd = mean(((y[x] - y[-x]) / 2)**2 for x in y)
    mse = mean(v*v for v in err.values())
    assert isclose(mse, bias*bias + shape + odd, abs_tol=1e-8)
    return [width, bias, sqrt(shape), sqrt(odd), sqrt(mse), 100*odd/mse,
            100*err[16]**2/(9*mse)]


def save(name, columns, rows):
    with (root / name).open("w", newline="", encoding="utf-8") as f:
        out = writer(f, lineterminator="\n")
        out.writerow(columns.split())
        for row in rows:
            out.writerow([round(v, 5) for v in row])


def main():
    bands = read("bands.csv")
    save("components.csv", "mask_um obs_minus_fit_nm even_shape_rms_nm "
         "odd_rms_nm rmse_nm odd_pct_squared_error right_band_pct_squared_error",
         [profile(bands, width) for width in (80, 120)])
    rows = []
    for r in read("registration.csv"):
        # Any symmetric predictor must assign both edge bands the same rise.
        # The midpoint minimizes the worst of the two absolute rise errors.
        left, right, pred = [700 * float(r[k]) for k in
                             ("obs_left", "obs_right", "sim_left")]
        assert r["sim_left"] == r["sim_right"]
        floor = abs(left-right)/2
        actual = max(abs(left-pred), abs(right-pred))
        assert actual + 1e-6 >= floor
        rows.append([float(r["shift_um"]), left, right, floor, actual,
                     700*float(r["rmse_R"])])
    save("edge_bounds.csv", "shift_um left_nm right_nm symmetric_minimax_nm "
         "fitted_max_error_nm profile_rmse_nm", rows)


if __name__ == "__main__":
    main()
