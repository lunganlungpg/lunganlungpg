<p>
<picture>
  <source media="(max-width: 600px)" srcset="assets/name-phone.svg">
  <img src="assets/name.svg" width="100%" alt="Lunganlung P. G., written over a map of wheat yield">
</picture>
</p>

I'm a Ph.D. scholar in agricultural statistics at [ICAR-IASRI](https://iasri.icar.gov.in/), New Delhi. I work on how to lay out field experiments, how to forecast crop yield, and how to use machine learning on crop and climate data.

The map behind my name shows wheat yield on 500 plots in 1910. All were the same size and were grown the same way, yet the best plot gave almost twice as much as the worst. A good layout compares crops fairly on land like that.

## Six to start with

Tap a picture to open the project.

<p align="center">
<a href="https://lunganlungpg.github.io/doe-arcade/"><img src="assets/field-season.svg" width="410" alt="Field Season, a game: sow varieties on soil you cannot see. A field of 32 plots, half of it with the soil still hidden."></a> <a href="https://lunganlungpg.github.io/doe-time-machine/"><img src="assets/old-trials.svg" width="410" alt="Old trials, replayed. The 70 ways to pick four of eight cups of tea, with the one right answer marked."></a> <a href="https://lunganlungpg.github.io/SpatioTemporal/"><img src="assets/space-and-time.svg" width="410" alt="Trials in space and time. Growth curves of six varieties and the five flight days that suit them all: 40, 60, 70, 90 and 140."></a> <a href="https://lunganlungpg.github.io/Splines/"><img src="assets/splines.svg" width="410" alt="Splines. Small overlapping humps and the smooth curve they add up to."></a> <a href="https://lunganlungpg.github.io/Max-min-Design/"><img src="assets/max-min-design.svg" width="410" alt="Max-min design. 480 seeds shared between five treatments so that the power is 90% instead of 76%."></a> <a href="https://github.com/lunganlungpg/agribiostat"><img src="assets/agristat.svg" width="410" alt="agristat for R. A biplot that shows which barley varieties suit which places in Minnesota."></a>
</p>

## More to try and use

The first three lists lead to pages that run in your browser, with nothing to install.

<details>
<summary><b>Plan an experiment</b>: budgets, protocols, flights, crossover trials</summary>
<br>

- [Split a budget](https://lunganlungpg.github.io/budget-pareto-doe/): between replicates, plots, sampling days and drone flights ([code](https://github.com/lunganlungpg/budget-pareto-doe))
- [Turn a protocol into a design](https://lunganlungpg.github.io/protocol-to-doe-compiler/): paste plain English, get the layout, the model and what is confounded ([code](https://github.com/lunganlungpg/protocol-to-doe-compiler))
- [Put a hunch into numbers](https://lunganlungpg.github.io/prior-elicitor-doe/): field knowledge in words becomes a prior, and the prior a layout ([code](https://github.com/lunganlungpg/prior-elicitor-doe))
- [Choose inspection days](https://lunganlungpg.github.io/survival-censoring-doe/): for germination, flowering or pests ([code](https://github.com/lunganlungpg/survival-censoring-doe))
- [Plan a drone flight](https://lunganlungpg.github.io/drone-swarm-tour-doe/): which plots to measure, and the route between them ([code](https://github.com/lunganlungpg/drone-swarm-tour-doe))
- [Use a field of any shape](https://lunganlungpg.github.io/gnn-irregular-doe/): draw it and let a small network lay it out ([code](https://github.com/lunganlungpg/gnn-irregular-doe))
- [Link trials of many institutes](https://lunganlungpg.github.io/federated-met-doe/): without sharing any yields ([code](https://github.com/lunganlungpg/federated-met-doe))
- [Plan a crossover trial](https://lunganlungpg.github.io/carryover-doe-gym/): with carry-over and drop-out ([code](https://github.com/lunganlungpg/carryover-doe-gym))
- [Improve a recipe batch by batch](https://lunganlungpg.github.io/bio-ferment-adaptive/): for sourdough or kombucha ([code](https://github.com/lunganlungpg/bio-ferment-adaptive))
- [Test the parts of a prompt](https://lunganlungpg.github.io/prompt-factorial-lab/): and find out which ones matter ([code](https://github.com/lunganlungpg/prompt-factorial-lab))
- [Search with gradients](https://lunganlungpg.github.io/diff-oed-mixed/): for the best layout under a mixed model ([code](https://github.com/lunganlungpg/diff-oed-mixed))
- [Swap two plots](https://lunganlungpg.github.io/woodbury-swap-core/): and see why the change can be judged in constant time ([code](https://github.com/lunganlungpg/woodbury-swap-core))
- [Solve a design as a spin problem](https://lunganlungpg.github.io/qubo-doe/): for block designs and Latin squares ([code](https://github.com/lunganlungpg/qubo-doe))

</details>

<details>
<summary><b>Check a design and read the result</b>: mistakes, aliases, floods, neighbours</summary>
<br>

- [Check a design table](https://lunganlungpg.github.io/doe-unit-test/): for confounding, pseudoreplication and too little power ([code](https://github.com/lunganlungpg/doe-unit-test))
- [Audit a randomisation](https://lunganlungpg.github.io/randomization-audit/): does the F test still hold for an optimised layout? ([code](https://github.com/lunganlungpg/randomization-audit))
- [Listen to a layout](https://lunganlungpg.github.io/sonify-doe/): clean ones are in tune, confounded ones are not ([code](https://github.com/lunganlungpg/sonify-doe))
- [Face an opponent](https://lunganlungpg.github.io/adversarial-redteam-doe/): who looks for the field trend that hurts your layout most ([code](https://github.com/lunganlungpg/adversarial-redteam-doe))
- [Design with the wrong model](https://lunganlungpg.github.io/misspec-doe-bench/): and compare how layouts hold up ([code](https://github.com/lunganlungpg/misspec-doe-bench))
- [Prepare for an unusual season](https://lunganlungpg.github.io/wasserstein-dro-doe/): with layouts that stay good when past seasons mislead ([code](https://github.com/lunganlungpg/wasserstein-dro-doe))
- [List the aliases](https://lunganlungpg.github.io/grobner-alias-doe/): which effects a factorial design cannot tell apart ([code](https://github.com/lunganlungpg/grobner-alias-doe))
- [Rescue a flooded trial](https://lunganlungpg.github.io/trial-rescue-doe/): what is left, and what to sow again ([code](https://github.com/lunganlungpg/trial-rescue-doe))
- [Measure effects on neighbours](https://lunganlungpg.github.io/causal-spillover-doe/): apart from the effect of the treatment itself ([code](https://github.com/lunganlungpg/causal-spillover-doe))
- [Find out what causes what](https://lunganlungpg.github.io/causal-dag-doe/): with the fewest experiments ([code](https://github.com/lunganlungpg/causal-dag-doe))
- [Get intervals you can trust](https://lunganlungpg.github.io/conformal-doe/): without assuming a normal distribution ([code](https://github.com/lunganlungpg/conformal-doe))
- [Predict from very few runs](https://lunganlungpg.github.io/tabular-fm-doe/): 4 to 30 of them, without fitting a model ([code](https://github.com/lunganlungpg/tabular-fm-doe))

</details>

<details>
<summary><b>Learn by playing</b>: boosting, kernels, split plots, Latin squares</summary>
<br>

- [Commit the classic mistakes](https://lunganlungpg.github.io/experimental-design-gone-wrong/): and watch the p-values lie ([code](https://github.com/lunganlungpg/experimental-design-gone-wrong))
- [Gradient boosting](https://lunganlungpg.github.io/gradient-boosting-/): three experiments and a quiz ([code](https://github.com/lunganlungpg/gradient-boosting-))
- [Gaussian processes](https://lunganlungpg.github.io/gaussian-process-/): add data, change the kernel, watch the uncertainty move ([code](https://github.com/lunganlungpg/gaussian-process-))
- [The RBF kernel](https://lunganlungpg.github.io/rbf-kernel-/): change γ, add points and watch a classifier update ([code](https://github.com/lunganlungpg/rbf-kernel-))
- [A split plot in 3D](https://lunganlungpg.github.io/origami-splitplot/): unfold it to see its error terms ([code](https://github.com/lunganlungpg/origami-splitplot))
- [Rank twenty recipes](https://lunganlungpg.github.io/crowd-kitchen-doe/): when each person tastes only three ([code](https://github.com/lunganlungpg/crowd-kitchen-doe))
- [Art from Latin squares](https://lunganlungpg.github.io/art-generative-latin/): posters and quilts ([code](https://github.com/lunganlungpg/art-generative-latin))

</details>

<details>
<summary><b>Install a package</b>: for R, Python and Docker</summary>
<br>

- [agristat](https://github.com/lunganlungpg/agribiostat): from field layout to ANOVA, post-hoc tests and AMMI biplots, in R
- [Max-min-Design](https://github.com/lunganlungpg/Max-min-Design): sample sizes for comparing treatments on a yes/no outcome, in Python and R
- [aiml_sp-tm](https://github.com/lunganlungpg/aiml_sp-tm): where to plant and when to observe, in R
- [stage-aware-dsd-followup](https://github.com/lunganlungpg/stage-aware-dsd-followup): follow-up of definitive screening designs, in Python and R
- [agri-rf-forecasting](https://github.com/lunganlungpg/agri-rf-forecasting): crop yield and other time series with random forests, in Python and R
- [agri-svm-classification](https://github.com/lunganlungpg/agri-svm-classification): crops told apart with support vector machines, in Python and R
- [rabi-crop-doctor](https://github.com/lunganlungpg/rabi-crop-doctor): leaf disease in Rabi crops, as an Android app, a web app and packages

**Python**

```bash
pip install git+https://github.com/lunganlungpg/Max-min-Design.git
pip install git+https://github.com/lunganlungpg/agri-rf-forecasting.git
pip install git+https://github.com/lunganlungpg/agri-svm-classification.git
pip install git+https://github.com/lunganlungpg/rabi-crop-doctor.git
```

Import names, in the same order: `maxmin_designs`, `agrirf`, `agrisvm`, `rabi_crop_doctor`.

**R**

```r
remotes::install_github("lunganlungpg/agribiostat")
remotes::install_github("lunganlungpg/Max-min-Design", subdir = "R-package")
remotes::install_github("lunganlungpg/agri-rf-forecasting")
remotes::install_github("lunganlungpg/agri-svm-classification")
remotes::install_github("lunganlungpg/aiml_sp-tm")
remotes::install_github("lunganlungpg/rabi-crop-doctor", subdir = "R-package")
```

Package names, in the same order: `agristat`, `maxmindesign`, `agrirf`, `agrisvm`, `aimlsptm`, `rabidoctor`.

**Docker**

```bash
docker run --rm ghcr.io/lunganlungpg/max-min-design
docker run --rm ghcr.io/lunganlungpg/agri-rf-forecasting
docker run --rm ghcr.io/lunganlungpg/agri-svm-classification
docker run --rm ghcr.io/lunganlungpg/aiml_sp-tm
docker run --rm ghcr.io/lunganlungpg/rabi-crop-doctor
docker run --rm -p 3333:3333 ghcr.io/lunganlungpg/ble-demystified
```

</details>

<details>
<summary><b>Other work</b>: Kotlin, Bluetooth, a youth market survey</summary>
<br>

- [prj_kotlin](https://github.com/lunganlungpg/prj_kotlin): Kotlin in 18 lessons for people who work with data
- [ble-demystified](https://lunganlungpg.github.io/ble-demystified/): how Bluetooth Low Energy works, with a page to try ([code](https://github.com/lunganlungpg/ble-demystified))
- Youth market survey 2026–2027: [market trends](https://github.com/lunganlungpg/youth-market-trends), [consumer needs](https://github.com/lunganlungpg/youth-consumer-needs), [careers](https://github.com/lunganlungpg/youth-careers), [startups and creators](https://github.com/lunganlungpg/youth-startups-creators), [money and technology](https://github.com/lunganlungpg/youth-money-technology), [lifestyle](https://github.com/lunganlungpg/youth-lifestyle)

</details>

## Get in touch

Write to [lunganlungpg@gmail.com](mailto:lunganlungpg@gmail.com).

Before the Ph.D. I took an M.Sc. in agricultural statistics at Dr. Rajendra Prasad Central Agricultural University, Pusa, a B.Sc. (Hons.) in agriculture at Central Agricultural University, Imphal, and a B.Sc. in zoology at Manipur University.
