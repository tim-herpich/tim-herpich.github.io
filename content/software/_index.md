---
title: "Software"
description: "Independent quantitative tools for portfolio analytics, investment performance, and financial risk, featuring Asset Alchemy and Value-at-Risk Arena, built with Python and Streamlit."
eyebrow: "Quantitative Tools & Applications"
introduction: "A selection of independently developed software projects that bring together quantitative modelling, financial analysis, and practical software engineering. These tools translate analytical concepts into accessible applications, with an emphasis on transparency, usability, and reproducible results."
software:
  - id: "assetalchemy"
    title: "Asset Alchemy"
    category: "Portfolio Analytics"
    logo:
      src: "/assets/images/assetalchemy-logo-mark.svg"
      alt: "Asset Alchemy logo"
      width: 40
      height: 40
    subtitle: "An Interactive Portfolio Analytics Platform"
    summary: "Asset Alchemy is a portfolio analytics application built with Python and Streamlit. It transforms investment transactions, historical market prices, and portfolio allocations into interactive insights on investment performance, portfolio risk, and diversification."
    description: "An independent software project combining portfolio accounting, time- and money-weighted returns, risk analytics, and allocation monitoring. Explore instruments and historical periods using imported Excel or CSV records, or start with the synthetic demonstration portfolio."
    technologies: [Python, Streamlit, Pandas, NumPy, SciPy, Plotly]
    domains: [Portfolio Analytics, Investment Performance, Risk Management, Financial Software]
    access:
      description: "The source repository is public only so that the application can run in the cloud. Interested in the implementation or a commercial use case? Contact me to discuss licensing."
      contact: "/#contact"
      label: "Contact Me About Licensing"
    license: "All rights reserved. Any commercial use of the application requires prior written permission from Tim Herpich. Any use of the source code also requires prior written permission. Public access to the repository does not grant a licence."
    application: "https://assetalchemy.streamlit.app/"
    application_invitation: "and choose Explore demo to play with a synthetic portfolio or upload your real portfolio. Change the analysis period and explore its performance, risk, and allocation."
    post: "/posts/2026-11-22-introducing-assetalchemy.markdown"
  - id: "value-at-risk-arena"
    title: "Value-at-Risk Arena"
    category: "Market Risk"
    logo:
      src: "/assets/images/value-at-risk-arena-logo-mark.svg"
      alt: "Value-at-Risk Arena logo"
      width: 40
      height: 40
    subtitle: "An AI Forecasting Model Against Classical Risk Models"
    summary: "Value-at-Risk Arena tests whether a pre-trained AI model can forecast market risk better than classical models. It compares Chronos-3, an open time-series model by Amazon, with historical simulation, GARCH, and filtered historical simulation on real ECB exchange rates since 2015."
    description: "An independent software project covering one-day Value-at-Risk for four currencies, with formal backtests and a separate test on data the AI model cannot have seen. The result so far: at 95% confidence, the AI model's forecast accuracy is not clearly different from that of the GARCH-based models. At 99%, it is too cautious and significantly less accurate than they are."
    technologies: [Python, Streamlit, Pandas, NumPy, SciPy, Plotly, PyTorch]
    domains: [Market Risk, Value-at-Risk, Model Validation, Machine Learning]
    license: "All rights reserved. Any use of the source code or the stored results requires prior written permission from Tim Herpich. Public access to the repository does not grant a licence."
    source: "https://github.com/tim-herpich/ValueAtRiskArena"
    application: "https://valueatriskarena.streamlit.app/"
    application_invitation: "and choose a test period and a confidence level to see which model wins. Then compare the daily forecasts and backtests for each currency."
    post: "/posts/2027-01-02-introducing-value-at-risk-arena.markdown"
---
