<img src="assets/banner.png" width="100%" alt="Lunganlung P. G. Agricultural statistics, experimental design and machine learning" />

I'm a Ph.D. research scholar in Agricultural Statistics at [ICAR-IASRI](https://iasri.icar.gov.in/), New Delhi. I work on how to lay out field experiments, how to forecast crop yield, and how to use machine learning on crop and climate data. Most of it ends up here as R and Python code you can run.

[Email](mailto:lunganlungpg@gmail.com) &nbsp;·&nbsp; [All repositories](https://github.com/lunganlungpg?tab=repositories) &nbsp;·&nbsp; [Container images](https://github.com/lunganlungpg?tab=packages)

## Projects

<p align="center">
  <a href="https://github.com/lunganlungpg/SpatioTemporal"><img src="assets/card-spatiotemporal.jpg" width="49%" alt="SpatioTemporal: field trial design in twelve simulations" /></a>
  <a href="https://github.com/lunganlungpg/Max-min-Design"><img src="assets/card-max-min-design.jpg" width="49%" alt="Max-min design: how to split samples when you compare pairs of treatments on a yes/no outcome" /></a>
  <a href="https://github.com/lunganlungpg/Splines"><img src="assets/card-splines.jpg" width="49%" alt="Splines: what B-splines and P-splines are, when to use them, and code that builds each type" /></a>
  <a href="https://github.com/lunganlungpg/gradient-boosting-"><img src="assets/card-gradient-boosting.jpg" width="49%" alt="Gradient boosting: a short course with eight lessons and a boosting library small enough to read" /></a>
  <a href="https://github.com/lunganlungpg/gaussian-process-"><img src="assets/card-gaussian-processes.jpg" width="49%" alt="Gaussian processes: a readable NumPy library and an interactive playground" /></a>
  <a href="https://github.com/lunganlungpg/agribiostat"><img src="assets/card-agribiostat.jpg" width="49%" alt="agribiostat: an R package from field layout to ANOVA, post-hoc tests and AMMI biplots" /></a>
</p>

### Try one in your browser

These open as interactive pages, with nothing to install.

| Page | What you can do |
| :-- | :-- |
| [Field trial design](https://lunganlungpg.github.io/SpatioTemporal/) | Balance a layout, see how spatial correlation distorts a t-test, choose flight dates |
| [Field Season, a game](https://lunganlungpg.github.io/doe-arcade/) | Lay out trials on fields you cannot see through, survive hail and Reviewer 2, challenge a friend |
| [The p-Hacker's Crime Lab](https://lunganlungpg.github.io/experimental-design-gone-wrong/) | Commit the classic mistakes of experimental design and watch the p-values lie |
| [Splines](https://lunganlungpg.github.io/Splines/) | Drag a curve into shape, tune the smoothing, compare ways of joining points |
| [Gradient boosting](https://lunganlungpg.github.io/gradient-boosting-/) | Run three experiments and take a quiz |
| [RBF kernel](https://lunganlungpg.github.io/rbf-kernel-/) | Change γ, add your own points and watch a classifier update |
| [Gaussian processes](https://lunganlungpg.github.io/gaussian-process-/) | Click to add data, change the kernel and watch the uncertainty move |

<details>
<summary><b>29 more pages about designing experiments</b></summary>
<br>

Each is a page to try and a repository with the code, the mathematics and tests.

**Plan a trial**

| Page | What you can do |
| :-- | :-- |
| [budget-pareto-doe](https://lunganlungpg.github.io/budget-pareto-doe/) | Divide a budget over replicates, plots, sampling days and drone flights |
| [protocol-to-doe-compiler](https://lunganlungpg.github.io/protocol-to-doe-compiler/) | Paste a protocol in plain English, get the design, the model and the confounding |
| [prior-elicitor-doe](https://lunganlungpg.github.io/prior-elicitor-doe/) | Turn field knowledge in words into a prior, and the prior into a layout |
| [origami-splitplot](https://lunganlungpg.github.io/origami-splitplot/) | Unfold a split plot in three dimensions to see its error terms |
| [diff-oed-mixed](https://lunganlungpg.github.io/diff-oed-mixed/) | Find a layout for a mixed model by gradient search |
| [woodbury-swap-core](https://lunganlungpg.github.io/woodbury-swap-core/) | See why one swap of two plots can be judged in constant time |
| [qubo-doe](https://lunganlungpg.github.io/qubo-doe/) | Write block designs and Latin squares as spin problems and solve them |
| [grobner-alias-doe](https://lunganlungpg.github.io/grobner-alias-doe/) | List which effects a factorial design cannot tell apart |
| [survival-censoring-doe](https://lunganlungpg.github.io/survival-censoring-doe/) | Choose inspection days for germination, flowering or pests |

**Check a layout**

| Page | What you can do |
| :-- | :-- |
| [doe-unit-test](https://lunganlungpg.github.io/doe-unit-test/) | Find confounding, pseudoreplication and too little power in a design table |
| [randomization-audit](https://lunganlungpg.github.io/randomization-audit/) | Test whether the F test still holds for an optimised layout |
| [sonify-doe](https://lunganlungpg.github.io/sonify-doe/) | Listen to a layout: clean ones are in tune, confounded ones are not |
| [adversarial-redteam-doe](https://lunganlungpg.github.io/adversarial-redteam-doe/) | Let an opponent look for the field trend that hurts most |
| [misspec-doe-bench](https://lunganlungpg.github.io/misspec-doe-bench/) | Compare layouts when the model of the field is wrong |
| [wasserstein-dro-doe](https://lunganlungpg.github.io/wasserstein-dro-doe/) | Look for layouts that stay good when past seasons mislead |
| [conformal-doe](https://lunganlungpg.github.io/conformal-doe/) | Get intervals that need no normal distribution |

**Fields, plots and drones**

| Page | What you can do |
| :-- | :-- |
| [drone-swarm-tour-doe](https://lunganlungpg.github.io/drone-swarm-tour-doe/) | Plan which plots to measure and the flight between them |
| [gnn-irregular-doe](https://lunganlungpg.github.io/gnn-irregular-doe/) | Draw a field of any shape and let a small network lay it out |
| [causal-spillover-doe](https://lunganlungpg.github.io/causal-spillover-doe/) | Separate the effect of a treatment from the effect on its neighbours |
| [trial-rescue-doe](https://lunganlungpg.github.io/trial-rescue-doe/) | See what is left after a flood, and what to sow again |
| [federated-met-doe](https://lunganlungpg.github.io/federated-met-doe/) | Connect trials of several institutions without sharing yields |

**Runs one after another**

| Page | What you can do |
| :-- | :-- |
| [bio-ferment-adaptive](https://lunganlungpg.github.io/bio-ferment-adaptive/) | Improve a sourdough or kombucha recipe batch by batch |
| [carryover-doe-gym](https://lunganlungpg.github.io/carryover-doe-gym/) | Plan crossover trials with carry-over and drop-out |
| [prompt-factorial-lab](https://lunganlungpg.github.io/prompt-factorial-lab/) | Find out which part of a prompt matters |
| [causal-dag-doe](https://lunganlungpg.github.io/causal-dag-doe/) | Find the fewest experiments that show what causes what |
| [tabular-fm-doe](https://lunganlungpg.github.io/tabular-fm-doe/) | Predict from 4 to 30 runs without fitting a model |

**For everyone**

| Page | What you can do |
| :-- | :-- |
| [doe-time-machine](https://lunganlungpg.github.io/doe-time-machine/) | Replay famous trials with the original tea, barley, wheat and pea data |
| [crowd-kitchen-doe](https://lunganlungpg.github.io/crowd-kitchen-doe/) | Rank twenty recipes with many people who taste three each |
| [art-generative-latin](https://lunganlungpg.github.io/art-generative-latin/) | Make posters and quilts from Latin squares |

</details>

### More projects

| Project | What it does | Language |
| :-- | :-- | :-- |
| [agri-rf-forecasting](https://github.com/lunganlungpg/agri-rf-forecasting) | Random forest forecasting of crop yield and other time series | Python, R |
| [agri-svm-classification](https://github.com/lunganlungpg/agri-svm-classification) | Support vector machines for crop classification | Python, R |
| [aiml_sp-tm](https://github.com/lunganlungpg/aiml_sp-tm) | Spatio-temporal experimental design, incomplete blocks and field maps | R |
| [stage-aware-dsd-followup](https://github.com/lunganlungpg/stage-aware-dsd-followup) | Companion code for stage-aware follow-up definitive screening designs | Python |
| [rabi-crop-doctor](https://github.com/lunganlungpg/rabi-crop-doctor) | Offline leaf-disease diagnosis for Rabi crops, as an Android app and a web app | Python, JS, R |
| [ble-demystified](https://github.com/lunganlungpg/ble-demystified) | Interactive Bluetooth Low Energy explainer with an ESP32 sketch | JS |

<details>
<summary><b>Install commands</b></summary>
<br>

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

## Background

| Degree | Institution |
| :-- | :-- |
| Ph.D., Agricultural Statistics *(ongoing)* | ICAR-Indian Agricultural Statistics Research Institute, New Delhi |
| M.Sc., Agricultural Statistics | Dr. Rajendra Prasad Central Agricultural University, Pusa, Bihar |
| B.Sc. (Hons.), Agriculture | Central Agricultural University, Imphal |
| B.Sc., Zoology | Manipur University |

**Tools I use:** R, Python, scikit-learn, TensorFlow, JavaScript, Node.js, Bash, PostgreSQL, MySQL, LaTeX, Git and Linux.

## Activity

<p align="center">
  <img src="profile/stats.svg" height="180" alt="GitHub stats" />
  <img src="profile/top-langs.svg" height="180" alt="Most used languages" />
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="profile/snake-dark.svg" />
  <img src="profile/snake.svg" width="100%" alt="Contribution calendar being eaten by a snake" />
</picture>

<details>
<summary><b>Streak and contribution graph</b></summary>
<br>

<img src="https://streak-stats.demolab.com?user=lunganlungpg&background=F4EFE3&border=F4EFE3&stroke=D9D1BD&ring=2443B8&fire=C9441F&currStreakNum=14213A&currStreakLabel=14213A&sideNums=14213A&sideLabels=3B4660&dates=5B6478" width="100%" alt="GitHub streak" />

<img src="https://github-readme-activity-graph.vercel.app/graph?username=lunganlungpg&bg_color=f4efe3&color=3b4660&title_color=14213a&line=2443b8&point=c9441f&area=true&area_color=8fa9e8&hide_border=true&radius=0" width="100%" alt="Contribution graph" />

<img src="https://komarev.com/ghpvc/?username=lunganlungpg&label=Profile%20views&color=2443b8&style=flat-square" alt="Profile views" />

</details>
