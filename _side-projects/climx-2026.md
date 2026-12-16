---
layout: workshop
title: "ClimX 2026"
date: 2026-12-15
category: "Side Project"
type: competition
category_url: "/side-projects/"
thumbnail: "/assets/images/content/climx-2026.jpg"
thumbnail_webp: "/assets/images/content/climx-2026.webp"
subtitle: "December 15, 2026"
description: "Entry to the ClimX main track, a Kaggle challenge to emulate the NorESM2-MM Earth system model and its climate extremes under an unseen emissions scenario. An analog emulator built from the training runs' own years, finishing 18th of 475 teams."
tags: [climate, emulation, climate-extremes, earth-system-models, kaggle, machine-learning]
breadcrumb:
  - name: "Home"
    url: "/"
  - name: "Engagement"
    url: "/engagement-archive/"
  - name: "Side Projects"
    url: "/side-projects/"
  - name: "ClimX 2026"
---

## The challenge

The [ClimX main track](https://www.kaggle.com/competitions/climx-main-track) is the launch challenge of the [ClimX benchmark](https://ipl-uv.github.io/ClimX/), run by the Image and Signal Processing Lab of the Universitat de València with prizes from ESA Φ-lab. It closed on 15 December 2026 with 475 teams on the leaderboard. The task is to emulate an Earth system model, NorESM2-MM: given only the forcings (greenhouse gas concentrations and monthly aerosol emission maps), produce daily maps of seven surface variables, from temperature and precipitation to humidity, pressure and wind, for 2015 to 2100. Training data are the model's historical run and three future scenarios (SSP1-2.6, SSP3-7.0, SSP5-8.5); the test is the held-out middle scenario, SSP2-4.5.

The score is not computed on the daily maps themselves. The official code turns them into 15 annual indices of climate extremes (hottest day, coldest night, frost days, warm spells, five-day rainfall maxima, dry spells and others), and each index is compared with the model's own run, cell by cell, as a normalised Nash-Sutcliffe efficiency averaged over land regions. A score of 0 means predicting each cell's long-term mean; the winning entry reached 0.125.

Those numbers look low, and that is the interesting part of the problem. The test run is a single realisation: its year-to-year weather follows the model's internal variability, which the forcings do not determine. An emulator that knew the forced response of every cell and index exactly would still miss that part. My own estimate, from smooth fits of the truth corrected for the run's internal variability, put such a perfect forced response at about 0.120. The top of the leaderboard sits above that line. Either my estimate is off, or the winning entry recovers some of the run's own variability, and which of the two it is remains the question I am left with.

## The approach

With only three training scenarios, every statistical relation between forcing and climate is estimated from three examples. I went for an analog emulator that keeps the model's own physics in the output: each future year is assembled from daily fields of training years that the model actually produced, chosen and shifted to match the expected global warming of the target year. The warming coordinate comes from the forcings alone, as a weighted mix of the training runs whose forcings bracket SSP2-4.5. Per-cell responses then map the donor days onto the target climate, with separate treatment for quantities that behave nonlinearly near thresholds, such as frost and freezing days.

The rules allow an unweighted mean over realisations of the same emulator, so the submitted entry averages many realisations from two generators of daily fields. The last improvement corrected the emulator's late-century warm bias by region and season, with every candidate correction derived from the training runs.

Local validation on the held-out scenario agreed with the public leaderboard to about 0.0001 on every submission, which made it possible to run several hundred experiments without spending submissions on them.

## A second track: running the physics

Alongside the emulator I started a different line: instead of learning the model's behaviour from its output, run the model's physics. If NorESM2-MM is started from its exact 2015 state and driven by the SSP2-4.5 forcings, it reproduces the test run exactly. What limits that route is how much of the 2015 state can be recovered from the surface fields in the training data, and how long an imperfect model keeps it. To test it I began porting the atmospheric physics of CAM6, the atmosphere of NorESM2, to Julia (CAMPhysics.jl), with each scheme checked against the Fortran original to round-off on fields dumped from real NorESM2 runs. That port was not ready to produce a submission by the deadline; the work continues on its own.

## Result

**0.108 region-wise nNSE, 18th of 475 teams** on the [leaderboard](https://www.kaggle.com/competitions/climx-main-track/leaderboard). The public leaderboard scores the whole SSP2-4.5 run, so it is also the final ranking. I joined a month before the close, on 16 November, at 0.087 and 83rd place.

<div class="row mt-4 mb-4 justify-content-center">
<div class="col-lg-8 col-md-10">
<picture>
  <source type="image/webp" srcset="/assets/images/content/climx-2026.webp">
  <img src="/assets/images/content/climx-2026.jpg" class="img-fluid mx-auto d-block img-rd-md zoomable" alt="Final ClimX leaderboard, score by rank on a log scale, with the 18th place highlighted" loading="lazy" style="padding: 2.5%;">
</picture>
</div>
</div>

## What I tried that didn't work

A physically richer warming coordinate, a two-box energy balance model with separate responses to greenhouse gases and aerosols, fitted the training scenarios better and predicted SSP2-4.5 worse than the simple forcing mix. With three scenarios, the slow part of that model is not identified.

The run's own state at the start of the scenario helped only in the first few years. Forecasting it further, from the shared 2015 state of the training runs, did not carry past 2019.

Averaging away the emulator's own member-to-member scatter made the fields closer to the expected climate, but not closer to the one realisation that is scored, so it did not raise the score. And per-cell error maps learned on one held-out training scenario did not carry over to another: the errors that remain are specific to each run.

## Artefacts

- **Competition page:** [kaggle.com/competitions/climx-main-track](https://www.kaggle.com/competitions/climx-main-track)
- **ClimX benchmark:** [ipl-uv.github.io/ClimX](https://ipl-uv.github.io/ClimX/)
