<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/banner-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/banner-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" width="100%" alt="Lunganlung P. G., agricultural statistics and experimental design. A wheat field of 60 plots in front of hills, some plots greener and taller than others.">
</picture>
</p>

I design field experiments and write the software to plan and analyse them. I am a PhD scholar in agricultural statistics at [ICAR-IASRI](https://iasri.icar.gov.in/), New Delhi.

[Read the preprint](https://lunganlungpg.github.io/stage-aware-dsd-followup/) · [Play the field game](https://lunganlungpg.github.io/doe-arcade/) · [Email me](mailto:lunganlungpg@gmail.com)

## Which plot gets which treatment?

<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/layout-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/layout-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/layout-dark.svg">
  <img src="assets/layout-light.svg" width="100%" alt="A field of 60 plots with varieties A to D. In a random layout variety C stands on soil 2.6% better than the field and B on soil 1.6% worse. After three swaps all four are within 0.1%.">
</picture>
</p>

This field is real, and so is the one in the banner. In 1910 every plot grew the same wheat, yet yields ranged from 3.2 to 4.6 pounds. A random draw can hand one variety the better soil; three well-chosen swaps even it out.

- [**aimlsptm**](https://github.com/lunganlungpg/aiml_sp-tm): an R package for incomplete-block layouts and observation schedules, planned together with machine learning.
- [**woodbury-swap-core**](https://github.com/lunganlungpg/woodbury-swap-core): judges a swap of two plots in about 0.1 microseconds, even with 1000 treatments. C++ with Python and R bindings. [Try it](https://lunganlungpg.github.io/woodbury-swap-core/)
- [**stage-aware-dsd-followup**](https://github.com/lunganlungpg/stage-aware-dsd-followup): which runs to add after a definitive screening design. An interactive preprint with Prabhakar Verma. [Read it](https://lunganlungpg.github.io/stage-aware-dsd-followup/)

## When should you measure?

<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/dates-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/dates-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/dates-dark.svg">
  <img src="assets/dates-light.svg" width="100%" alt="A wheat plant on days 40, 60, 70, 90 and 140, from seedling to ripe ear, each with a drone above it.">
</picture>
</p>

Five drone flights on days 40, 60, 70, 90 and 140 suit six genotypes at once. In simulation they compare the timing of growth with 56% less error than a flight every 20 days.

- [**SpatioTemporal**](https://github.com/lunganlungpg/SpatioTemporal): twelve worked examples on where to plant, when to measure and which model to fit. [Try it](https://lunganlungpg.github.io/SpatioTemporal/)

## How many seeds does each treatment need?

<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/seeds-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/seeds-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/seeds-dark.svg">
  <img src="assets/seeds-light.svg" width="100%" alt="480 seeds drawn as dots in five round heads: control 180, bio-priming 120, and hydro-priming, fungicide and integrated treatment 60 each.">
</picture>
</p>

A treatment that appears in more comparisons deserves more seeds. Shared this way, 480 seeds reach 90% power; equal shares reach 76%.

- [**Max-min-Design**](https://github.com/lunganlungpg/Max-min-Design): sample sizes for yes-or-no outcomes such as germination, building on Singh and Davidov (2026). Web app, Android app, R and Python. [Try it](https://lunganlungpg.github.io/Max-min-Design/)

## What do the results say?

<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/grains-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/grains-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/grains-dark.svg">
  <img src="assets/grains-light.svg" width="100%" alt="500 grains stacked by yield, from 2.7 to 5.2 pounds, piling up around 4 pounds.">
</picture>
</p>

One grain for each of the 500 small plots of 1910. Same wheat, same care, and still this much spread: that is the noise an analysis has to see through.

- [**agristat**](https://github.com/lunganlungpg/agribiostat): an R package that goes from field layout through ANOVA, AMMI biplots and GWAS to thesis tables.
- [**field-trial-analyser**](https://github.com/lunganlungpg/field-trial-analyser): paste a trial and get the ANOVA. R runs inside your browser, so the data never leave it. [Open it](https://lunganlungpg.github.io/field-trial-analyser/)
- [**agri-rf-forecasting**](https://github.com/lunganlungpg/agri-rf-forecasting): crop yield forecasts with random forests, in Python and R. [See how it works](https://lunganlungpg.github.io/agri-rf-forecasting/)
- [**agri-svm-classification**](https://github.com/lunganlungpg/agri-svm-classification): crop and disease classification with support vector machines, in Python and R. [See how it works](https://lunganlungpg.github.io/agri-svm-classification/)
- [**rabi-crop-doctor**](https://github.com/lunganlungpg/rabi-crop-doctor): names leaf diseases of winter crops from a photo, in English and Hindi. Android and web. [Open it](https://lunganlungpg.github.io/rabi-crop-doctor/)

## Try an idea in your browser

<table>
  <tr>
    <td width="33%" align="center" valign="top">
      <a href="https://lunganlungpg.github.io/doe-arcade/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tile-season-dark.svg"><img src="assets/tile-season-light.svg" width="100%" alt="A field where half of the plots still hide their soil"></picture></a>
      <br><a href="https://lunganlungpg.github.io/doe-arcade/"><b>Field Season</b></a>
      <br>Sow on soil you cannot see
      <br><a href="https://github.com/lunganlungpg/doe-arcade">code</a>
    </td>
    <td width="33%" align="center" valign="top">
      <a href="https://lunganlungpg.github.io/experimental-design-gone-wrong/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tile-wrong-dark.svg"><img src="assets/tile-wrong-light.svg" width="100%" alt="A bell curve whose golden tail earns three stars"></picture></a>
      <br><a href="https://lunganlungpg.github.io/experimental-design-gone-wrong/"><b>Design Gone Wrong</b></a>
      <br>Watch p-values lie
      <br><a href="https://github.com/lunganlungpg/experimental-design-gone-wrong">code</a>
    </td>
    <td width="33%" align="center" valign="top">
      <a href="https://lunganlungpg.github.io/doe-time-machine/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tile-machine-dark.svg"><img src="assets/tile-machine-light.svg" width="100%" alt="A Latin square of five colours in five rows"></picture></a>
      <br><a href="https://lunganlungpg.github.io/doe-time-machine/"><b>DoE Time Machine</b></a>
      <br>Replay the trials of Fisher and Yates
      <br><a href="https://github.com/lunganlungpg/doe-time-machine">code</a>
    </td>
  </tr>
</table>

More pages, nothing to install:

<details>
<summary><b>Plan a trial</b> (12 pages)</summary>
<br>

- [**Budget Pareto DoE**](https://lunganlungpg.github.io/budget-pareto-doe/): allocate budgets across replicates, plots, sampling days and drone flights ([code](https://github.com/lunganlungpg/budget-pareto-doe))
- [**Protocol-to-DoE Compiler**](https://lunganlungpg.github.io/protocol-to-doe-compiler/): turns a plain-English protocol into a layout, Hasse diagram and mixed model, and warns about confounding ([code](https://github.com/lunganlungpg/protocol-to-doe-compiler))
- [**Prior Elicitor DoE**](https://lunganlungpg.github.io/prior-elicitor-doe/): convert field knowledge and old yield maps into priors and robust layouts ([code](https://github.com/lunganlungpg/prior-elicitor-doe))
- [**Survival & Censoring DoE**](https://lunganlungpg.github.io/survival-censoring-doe/): optimal inspection schedules for germination, flowering and pest onset ([code](https://github.com/lunganlungpg/survival-censoring-doe))
- [**Drone Swarm Tour DoE**](https://lunganlungpg.github.io/drone-swarm-tour-doe/): joint plot selection and UAV flight routing per battery ([code](https://github.com/lunganlungpg/drone-swarm-tour-doe))
- [**GNN Irregular DoE**](https://lunganlungpg.github.io/gnn-irregular-doe/): graph neural network layouts for irregular field geometries ([code](https://github.com/lunganlungpg/gnn-irregular-doe))
- [**Federated MET DoE**](https://lunganlungpg.github.io/federated-met-doe/): multi-institute bridging trials without sharing raw yield data ([code](https://github.com/lunganlungpg/federated-met-doe))
- [**Carryover DoE Gym**](https://lunganlungpg.github.io/carryover-doe-gym/): RL environment for crossover trials with carryover, dropout and drift ([code](https://github.com/lunganlungpg/carryover-doe-gym))
- [**Differentiable OED (Mixed)**](https://lunganlungpg.github.io/diff-oed-mixed/): gradient search over soft field layouts under mixed models ([code](https://github.com/lunganlungpg/diff-oed-mixed))
- [**QUBO DoE**](https://lunganlungpg.github.io/qubo-doe/): block designs, orthogonal arrays and Latin hypercubes as spin problems ([code](https://github.com/lunganlungpg/qubo-doe))
- [**Prompt Factorial Lab**](https://lunganlungpg.github.io/prompt-factorial-lab/): fractional factorial experiments for LLM prompts and agent settings ([code](https://github.com/lunganlungpg/prompt-factorial-lab))
- [**Bio-Ferment Adaptive**](https://lunganlungpg.github.io/bio-ferment-adaptive/): sequential adaptive design for fermentation and recipe optimization ([code](https://github.com/lunganlungpg/bio-ferment-adaptive))

</details>

<details>
<summary><b>Test a design before you trust it</b> (12 pages)</summary>
<br>

- [**DoE Unit Test**](https://lunganlungpg.github.io/doe-unit-test/): automated checks for confounding, pseudoreplication and low power ([code](https://github.com/lunganlungpg/doe-unit-test))
- [**Randomization Audit**](https://lunganlungpg.github.io/randomization-audit/): verify whether the F test still holds under optimized layouts ([code](https://github.com/lunganlungpg/randomization-audit))
- [**Adversarial Red-Team DoE**](https://lunganlungpg.github.io/adversarial-redteam-doe/): find worst-case field trends, lost plots and correlations against a layout ([code](https://github.com/lunganlungpg/adversarial-redteam-doe))
- [**Misspecification Benchmark**](https://lunganlungpg.github.io/misspec-doe-bench/): stress-test layouts across 7 field surfaces, lost plots and heavy tails ([code](https://github.com/lunganlungpg/misspec-doe-bench))
- [**Wasserstein DRO DoE**](https://lunganlungpg.github.io/wasserstein-dro-doe/): distributionally robust layouts when past seasons mislead ([code](https://github.com/lunganlungpg/wasserstein-dro-doe))
- [**Gröbner Alias DoE**](https://lunganlungpg.github.io/grobner-alias-doe/): exact aliasing, word lengths and estimable models via Gröbner bases ([code](https://github.com/lunganlungpg/grobner-alias-doe))
- [**Trial Rescue DoE**](https://lunganlungpg.github.io/trial-rescue-doe/): recover lost comparisons and size bridging trials after flood or damage ([code](https://github.com/lunganlungpg/trial-rescue-doe))
- [**Causal Spillover DoE**](https://lunganlungpg.github.io/causal-spillover-doe/): separate direct, neighbour spillover and whole-field treatment effects ([code](https://github.com/lunganlungpg/causal-spillover-doe))
- [**Causal DAG DoE**](https://lunganlungpg.github.io/causal-dag-doe/): minimal multi-factor interventions to identify causal graph edges ([code](https://github.com/lunganlungpg/causal-dag-doe))
- [**Conformal DoE**](https://lunganlungpg.github.io/conformal-doe/): distribution-free conformal intervals for blocks, split plots and fields ([code](https://github.com/lunganlungpg/conformal-doe))
- [**Tabular FM DoE**](https://lunganlungpg.github.io/tabular-fm-doe/): in-context neural prediction from 4–30 runs compared with GPs ([code](https://github.com/lunganlungpg/tabular-fm-doe))
- [**Sonify DoE**](https://lunganlungpg.github.io/sonify-doe/): hear design quality: clean layouts play in tune, confounded ones clash ([code](https://github.com/lunganlungpg/sonify-doe))

</details>

<details>
<summary><b>Learn a method</b> (7 pages)</summary>
<br>

- [**Origami Split-Plot**](https://lunganlungpg.github.io/origami-splitplot/): unfold nested and crossed trials in 3D to see their error strata ([code](https://github.com/lunganlungpg/origami-splitplot))
- [**Splines**](https://lunganlungpg.github.io/Splines/): build a smooth curve from its basis functions ([code](https://github.com/lunganlungpg/Splines))
- [**Gradient Boosting**](https://lunganlungpg.github.io/gradient-boosting-/): three interactive experiments and a quiz ([code](https://github.com/lunganlungpg/gradient-boosting-))
- [**Gaussian Processes**](https://lunganlungpg.github.io/gaussian-process-/): add observations, switch kernels and watch the uncertainty change ([code](https://github.com/lunganlungpg/gaussian-process-))
- [**The RBF Kernel**](https://lunganlungpg.github.io/rbf-kernel-/): tune gamma and watch the decision boundary bend ([code](https://github.com/lunganlungpg/rbf-kernel-))
- [**Crowd Kitchen DoE**](https://lunganlungpg.github.io/crowd-kitchen-doe/): rank 20 dishes when each judge can taste only three ([code](https://github.com/lunganlungpg/crowd-kitchen-doe))
- [**Art from Latin Squares**](https://lunganlungpg.github.io/art-generative-latin/): posters and quilts that carry a proof ([code](https://github.com/lunganlungpg/art-generative-latin))

</details>

## Install

<details>
<summary><b>Commands for R, Python and Docker</b></summary>
<br>

**R** (`agristat`, `maxmindesign`, `agrirf`, `agrisvm`, `aimlsptm`, `rabidoctor`)
```r
remotes::install_github("lunganlungpg/agribiostat")
remotes::install_github("lunganlungpg/Max-min-Design", subdir = "R-package")
remotes::install_github("lunganlungpg/agri-rf-forecasting")
remotes::install_github("lunganlungpg/agri-svm-classification")
remotes::install_github("lunganlungpg/aiml_sp-tm")
remotes::install_github("lunganlungpg/rabi-crop-doctor", subdir = "R-package")
```

**Python** (`maxmin_designs`, `agrirf`, `agrisvm`, `rabi_crop_doctor`)
```bash
pip install git+https://github.com/lunganlungpg/Max-min-Design.git
pip install git+https://github.com/lunganlungpg/agri-rf-forecasting.git
pip install git+https://github.com/lunganlungpg/agri-svm-classification.git
pip install git+https://github.com/lunganlungpg/rabi-crop-doctor.git
```

**Docker**
```bash
docker run --rm ghcr.io/lunganlungpg/max-min-design
docker run --rm ghcr.io/lunganlungpg/agri-rf-forecasting
docker run --rm ghcr.io/lunganlungpg/agri-svm-classification
docker run --rm ghcr.io/lunganlungpg/aiml_sp-tm
docker run --rm ghcr.io/lunganlungpg/rabi-crop-doctor
```

</details>

## Background

- PhD in Agricultural Statistics, ICAR-IASRI, New Delhi (ongoing)
- MSc in Agricultural Statistics, Dr. Rajendra Prasad Central Agricultural University, Pusa
- BSc (Hons.) in Agriculture, Central Agricultural University, Imphal
- BSc in Zoology, Manipur University

Wheat yields: Mercer and Hall, 1911. The wheat plants are sketches; the flight days and seed numbers come from the linked repositories. [How the figures are drawn](tools/draw.py)
