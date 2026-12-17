# Mask width and thickness uniformity in selective InP growth

**[Read the full paper (PDF)](paper.pdf)**

## Introduction

In selective metalorganic vapor phase epitaxy (MOVPE), dielectric stripes leave a window of exposed crystal. Precursor that reaches the mask can diffuse toward the opening and increase deposition near its edges. A correct average growth rate can therefore conceal a thickness gradient across a device. This study separates transfer of the mean from transfer of the profile in indium phosphide (InP) growth.

## Methodology

Dupuis et al. [1] reported two optical profiles across a 40 µm opening at 590 °C and 50 mbar. Digitized growth ratios were multiplied by the 700 nm field stack. Nine equal 4 µm bands covered the inner 36 µm. Each band contributed one median. The outer 2 µm on each side were omitted because the optical resolution was about 1.5 µm. Thickness denotes a stack equivalent.

The steady gas model solves Laplace’s equation with zero flux on oxide and first-order consumption on crystal. At a supply height of 500 µm, fitting only the 80 µm profile gave a diffusivity-to-surface-rate ratio of 83.6 µm. The 120 µm prediction used that value unchanged. Each edge rise is the outer scored band minus the central band. The study tolerance was 35 nm per metric.

## Results

The model underestimated the right band by 114 nm and its rise by 119 nm. That band contributed 89.6% of squared profile error. Splitting the residual into its mean, symmetric shape and antisymmetric part gave root-mean-square contributions of 17.2, 22.4 and 28.6 nm. Their squares sum to the total mean square. The antisymmetric part, half the difference between mirrored bands, accounts for 50.7% of that total.

*Held-out thickness and edge rise in nm*

| Profile, 120 µm stripes | Mean | Left rise | Right rise | RMSE |
|---|---|---|---|---|
| Optical medians | 1,361 | 68 | 184 | — |
| Training mean | 1,155 | 0 | 0 | 212 |
| Diffusion model | 1,343 | 66 | 66 | 40 |

[Error decomposition](results/components.csv) · [Edge bounds](results/edge_bounds.csv) · [Calculation](profile_error.py)

## Discussion

A common prediction for the two edges minimizes its largest absolute error at their midpoint. Half the measured separation gives a lower bound of 58.0 nm at the published origin. Shifting both traces by +0.75 µm reduces the bound to 29.6 nm, yet the refitted model still misses an edge by 78.5 nm. At +1.50 µm the fitted maximum falls to 24.1 nm. The shifts test sensitivity. They do not measure the true offset.

## Conclusion

The model transferred the average growth enhancement across these two widths. Retuning a symmetric rate constant alone cannot reconcile both edges at the published positions. A scan registered to both physical mask edges would distinguish persistent asymmetry from coordinate error before selecting a mask width.

## References

1. N. Dupuis et al. Demonstration of planar thick InP layers by selective MOVPE. Journal of Crystal Growth 310 (2008), 4795–4798, Fig. 2b. doi:10.1016/j.jcrysgro.2008.07.095.

## Supporting analysis

[Executed notebook](growth.ipynb) · [Digitized profiles](profiles.csv) · [One-page recommendation](recommendation.pdf) · [Band data](results/bands.csv)

<details>
<summary>Detailed measurements, assumptions and source notes</summary>

![Optical data, band medians and diffusion predictions for calibration and held-out stripe widths. The right side of the held-out profile rises above the prediction.](results/overlay.png)

### Validation at a second mask width

N. Dupuis et al., [Demonstration of planar thick InP layers by selective MOVPE](https://doi.org/10.1016/j.jcrysgro.2008.07.095), *Journal of Crystal Growth* **310** (2008), 4795–4798. Only Fig. 2b on p. 4796 supplies observations. The two 900 µm long SiO₂ stripes enclose a 40 µm exposed window. Each stripe is 80 µm wide in calibration and 120 µm in validation. Both traces are GC2 at 590 °C and 50 mbar. No rate from a different figure is assigned to these traces.

The optical growth enhancement R compares local thickness with the unmasked field. The reference stack is seven repeats of 97 nm InP and 3 nm InAsP. Thus 700R nm is a **stack thickness equivalent**. The same field reference applies throughout. The model treats the stack as one effective material. No curve is divided by its center or fitted to its own amplitude.

#### Held-out results

| Profile at 120 µm | Mean R | Mean thickness | Pooled rise | Left / right rise | Profile RMSE |
|---|---:|---:|---:|---:|---:|
| Optical band medians | 1.944 | 1361 nm | 126 nm | 68 / 184 nm | — |
| Uniform training mean | 1.651 | 1155 nm | 0 nm | 0 / 0 nm | 212 nm |
| Simulated diffusion | 1.919 | 1343 nm | 66 nm | 66 / 66 nm | 40 nm |

Each statistic uses nine equally weighted 4 µm bands from −18 to +18 µm. Optical markers are summarized by the median within each band. Simulated values are spatial band averages. The center spans −2 to +2 µm, and edge bands span 14–18 µm from the center on either side. Pooled rise is the average of the two edge bands minus center. RMSE uses all nine bands. Values are rounded independently.

The working tolerance is 0.05 R (35 nm) each for mean error, RMSE, pooled rise error and both individual rise errors. This is an engineering screen chosen for this study. It has no status as a device specification or a confidence bound. Mean transfer passes. RMSE, pooled rise and right rise fail. The predicted right band is 114 nm too low in absolute thickness and its rise is 119 nm too low relative to center. The 80 µm calibration profile has measured mean R = 1.651 and pooled rise 77 nm versus 1.651 and 54 nm simulated.

**Optical limit.** Dupuis et al. report about 1.5 µm lateral resolution and distinguish the narrower overgrowth seen by a surface profiler (p. 4797). The outer 2 µm on each side remain visible in the overlay but are excluded from the primary score. An exploratory ten-band estimate over the full 40 µm gives mean R = 1.956 versus 1.930 simulated for the held-out case. The true peak at the dielectric is unresolved. No edge data from a different growth rate are spliced in.

### Model and sensitivity analysis

The notebook solves the 2D steady Laplace equation in the gas using cosine modes in the lateral coordinate and an analytical vertical solution. At the wafer plane, the mask admits no flux. Exposed crystal inside and outside the stripes consumes precursor with D ∂C/∂z = kₛ C for upward z. The top concentration is one. Reflection at the window center and at a distant side wall approximates a symmetric isolated pattern. Flux is divided by the analytical unmasked flux at the same domain height. This is a static, flat boundary with no advection, surface migration, facet evolution or optical convolution.

- **One fitted parameter.** Minimize the mean squared calibration residual in log parameter space. At H = 500 µm the fitted effective length D/kₛ is 83.6 µm. D and kₛ are inseparable here. The authors' 90 µm GC2 annotation did not enter the objective. The uniform baseline is the best constant on the same bands. Neither model is retuned on the held-out trace.
- **Convergence.** With half-width L = 1600 µm, halving the 0.25 µm spacing changes the largest held-out band value by less than 0.000005 R. The notebook tests the unmasked solution, integrated flux balance, solver convergence and symmetry. Moving L from 800 to 3200 µm at H = 500 µm has little effect.
- **Far field.** At fixed kinetics, H = 250 and 1000 µm give held-out means of 1.79 and 1.97. Refitting on the 80 µm trace alone gives 1.88 and 1.93 with lengths of 68.9 and 89.6 µm. The top boundary affects the apparent kinetic length. Very distant boundaries are numerical stress tests given the finite stripe length. A symmetric boundary cannot produce unequal sides. See [domain.csv](results/domain.csv).
- **Registration.** Adding +1.5 µm to the plotted coordinates of both traces and repeating calibration makes the pooled rise 89 nm versus 66 nm predicted and passes the screen. This is an intentionally large perturbation at the optical resolution scale. Resolution is not an estimate of registration error. The primary result retains the published origin. Using within-band means instead of medians reduces the observed 120 µm rise by 14 nm. See [registration.csv](results/registration.csv).

### Proposed measurement

Repeat the 120 µm geometry at identical settings. Acquire a high-resolution transverse profile registered to both physical mask edges, from unperturbed field through both stripes and the central opening to unperturbed field. Record a pre-growth step reference, correct for the oxide height, and reverse the scan to check tracking. Compare against the frozen calculation before any refit.

If the center and outer tails agree while a narrow excess remains pinned to a physical edge, investigate surface migration and facet kinetics. If the mismatch extends broadly into the exterior tails, test gas supply height and lateral transport first. An offset that disappears under physical registration would favor a measurement explanation. Retain the 80 µm pattern as a reference pending this test. Its lower observed pooled rise is useful evidence, but it does not establish an optimum.

</details>

## Reproduction and provenance

Use Python 3.12 from the repository root.

~~~sh
python -m pip install -r requirements.txt
python run.py
python profile_error.py
python memo.py
~~~

The runner executes the Python cells of [growth.ipynb](growth.ipynb) offline in order. The notebook also runs directly in Jupyter. The result tables and overlay are regenerated in [results](results). The error analysis rebuilds both diagnostic tables from the band and registration data. The final command regenerates the one-page recommendation.

The [source CSV](profiles.csv) contains 91 green crosses and 95 blue stars from the nominal window. Color assignment follows the mask spans on the shared axis. Only colored marker centers are read, excluding black dashed fits. The optional [extractor](extract.py) uses PDF point coordinates from the [author-hosted PDF](http://www.lmm.jussieu.fr/~lagree/TEXTES/MOCVD/JCG08dupuis.pdf). Run `python extract.py path/to/JCG08dupuis.pdf` to reproduce the CSV from that edition. Its SHA-256 is `76a65100acc00a7b0db543cd46323dcff46f1d149572fbfd41af5ac4851e3118`.

PDF x = 442.523 pt maps to 0 µm. The −150 and +150 µm ticks span 180.490 pt. R = 0 and 4 correspond to PDF y = 265.314 and 437.651 pt. Marker half-spans of about 0.735 pt imply conservative visual reading scales of ±1.25 µm and ±0.02 R (±14 nm). Vector extraction avoids pixel selection but does not establish instrument accuracy. Printed digits preserve traceability. Median absolute deviations describe local variation, including slope, and neighboring dots are not independent replicates.

The [MIT license](LICENSE) covers original project code and documentation. The paper and source observations retain their original rights.
