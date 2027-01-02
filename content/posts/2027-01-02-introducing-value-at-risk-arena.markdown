---
title: "Introducing Value-at-Risk Arena: Can AI Forecast Market Risk?"
slug: "introducing-value-at-risk-arena"
date: 2027-01-02
lastmod: 2027-01-02
author: "Tim Herpich"
images: ["/assets/images/social/value-at-risk-arena.jpg"]
featureimage: "/assets/images/value_at_risk_arena.png"
featureimagealt: "Value-at-Risk Arena application comparing an AI model with classical risk models"
description: "A pre-trained AI model competes with classical Value-at-Risk models on twelve years of real exchange rates. It keeps up at 95% confidence, but not at 99%."
summary: "Why I built Value-at-Risk Arena, what makes a fair test of an AI model difficult, and what the results say about forecasting market risk."
categories: [Finance, Risk Management, Software Engineering]
tags: [Value-at-Risk, Machine Learning, Python, Risk Management, Software Engineering]
comments: true
---

## Why I Built Value-at-Risk Arena

Banks, insurers, and asset managers share a simple question: how much could we lose by tomorrow? Value-at-Risk condenses the answer into a single limit that losses should exceed on only a small share of days. The classical models behind it have been around for decades. They are well understood and hard to beat.

Meanwhile, a new type of model has appeared. Pre-trained time-series models learn from large collections of data and can then forecast a new series without being fitted to it. I wanted to see how well this works in a field where errors are expensive and strong benchmarks exist.

Value-at-Risk Arena is my independent software project addressing that question. It lets Chronos-3, an open model by Amazon, compete with classical risk models on real exchange rates published by the European Central Bank (ECB).

## How the Contest Works

Each model forecasts the loss limit for the next trading day, at 95% and at 99% confidence. The investor holds US dollars, Swiss francs, British pounds, or Japanese yen and calculates in euro. The test runs from January 2015 to December 2026, with more than 3,000 days per currency and more than 120,000 forecasts in total.

**Historical simulation** takes the limit directly from past returns. Two versions compete, one using the last 250 days and one using the last 500.

**GARCH with Student-t residuals** describes how calm and turbulent days come in clusters, and allows for extreme moves.

**Filtered historical simulation** combines both ideas. The volatility comes from the GARCH model, the shape of the tail from the data.

**Chronos-3** sees the same five years of returns as the GARCH model and forecasts the limit directly. It is used as released, without fine-tuning.

Three questions then decide the contest. Is the number of breaches right? Are the breaches spread out over time? And whose forecasts are more accurate overall? Statistical tests show whether a difference is more than noise.

## The Hard Part Is a Fair Test

Backtests are easy to get wrong, and a pre-trained AI model adds new ways to do so.

**No look into the future.** A forecast may only use returns up to the previous day. Chronos-3 can break this rule without any warning. By default, it shares information between all series that are processed together. If neighbouring days are forecast in one batch, the later ones contain the very returns that the earlier ones should predict. Value-at-Risk Arena switches this off, and automated tests check the rule for every model.

**No memory.** A pre-trained model may already know the test period. Chronos-3 was trained on data up to 15 January 2025, and its published list of sources includes the ECB. A second, clean test therefore starts on the following day.

**No tuning.** All settings were fixed before the first full run.

## Who Wins?

The answer depends on the confidence level. The table shows the clean test. Forecast loss measures accuracy, and lower is better.

| Chronos-3 compared with | At 95% confidence | At 99% confidence |
|---|---|---|
| Historical simulation, 250 days | **Better** (4.7% lower loss) | No clear difference |
| Historical simulation, 500 days | **Better** (8.4% lower loss) | No clear difference |
| GARCH with Student-t | No clear difference | **Worse** (13.4% higher loss) |
| Filtered historical simulation | No clear difference | **Worse** (16.4% higher loss) |

The long test since 2015 leads to the same verdict in all eight comparisons, although the differences are not equally large.

**At 95%, the AI model keeps up.** It beats historical simulation and is not clearly different from the two GARCH-based models. That is remarkable for a general-purpose model that is never told it is looking at exchange rates.

**At 99%, it is too cautious.** In the long test, losses exceeded its limit on 48 occasions, where about 123 were expected. Its average limit was 1.47%, compared with 1.16% for GARCH. Caution may sound like a virtue in risk management. But a limit that is too high can tie up more capital than necessary, and it says less about the actual risk.

<figure>
  <img src="/assets/images/value_at_risk_arena_forecasts.png" alt="Daily returns of the US dollar in euro since 2015 with the 99% loss limits of GARCH and Chronos-3. The limit of Chronos-3 is larger than that of GARCH on almost every day." loading="lazy" decoding="async">
  <figcaption>US dollar held by a euro investor, 99% confidence. The limit of the AI model (blue) is larger than that of GARCH (orange) on almost every day. Source: ECB statistics, own calculations.</figcaption>
</figure>

On this evidence, the AI model is not a replacement for a good GARCH model, least of all for rare, extreme losses. But at 95% it comes close, without having been built for the task.

## What the Results Do Not Show

The clean test covers 501 trading days. At 99%, only about five breaches per currency are expected in that time, so the evidence is still thin. The results hold for four currencies, one-day forecasts, and one size of the AI model. Fine-tuning on financial data could change the picture, and so could other assets or longer horizons.

## Built with Python and Streamlit

Pandas and NumPy handle the data, the arch package estimates the GARCH model, and PyTorch runs Chronos-3. Everything is computed locally, without a paid AI service. A full run takes about 30 minutes on four processor cores.

The Streamlit application only reads the stored results. Visitors can switch between test periods, confidence levels, and currencies without waiting for a model.

## Try It and Read More

**Try it for yourself:** [**Explore Value-at-Risk Arena**](https://valueatriskarena.streamlit.app/), choose a test period and a confidence level, and see which model wins. If the application has not been used for a while, it needs a moment to wake up.

The [**project page on GitHub**](https://github.com/tim-herpich/ValueAtRiskArena) explains the method in detail, including all formulas, tests, and limits. Questions and ideas are welcome, so [**please contact me**]({{< relref "/" >}}#contact).

All rights reserved. Any use of the source code or the stored results requires my prior written permission. Public access to the repository does not grant a licence.

*Value-at-Risk Arena is intended for analytical and educational purposes and does not constitute investment advice.*
