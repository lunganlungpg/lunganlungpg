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
| [Splines](https://lunganlungpg.github.io/Splines/) | Drag a curve into shape, tune the smoothing, compare ways of joining points |
| [Gradient boosting](https://lunganlungpg.github.io/gradient-boosting-/) | Run three experiments and take a quiz |
| [RBF kernel](https://lunganlungpg.github.io/rbf-kernel-/) | Change γ, add your own points and watch a classifier update |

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
