---
url: https://www.federalreserve.gov/econres/notes/feds-notes/why-has-global-trade-remained-resilient-despite-high-trade-policy-uncertainty-20261124.html
published: 2026-11-24T21:31:00+00:00
source: econ
domain: finance
license: public-domain
---

# Why Has Global Trade Remained Resilient Despite High Trade Policy Uncertainty?

Trade policy uncertainty reached historic highs in 2025 and remained elevated through the first half of 2026, with media coverage increasingly focused on tariffs, shipping disruptions, and changing trade rules. Yet global trade continued to expand during this period, with little evidence of a widespread deterioration in trade flows. This apparent disconnect motivates three questions: Why has global trade remained resilient despite historically high trade policy uncertainty? When does trade policy uncertainty reduce trade? What adjustments have helped some countries limit large trade disruptions despite elevated trade policy uncertainty?

A key part of answering these questions is distinguishing between two ways of measuring trade uncertainty. We consider a **news-based** measure of **trade policy** uncertainty (TNU), which counts trade-related terms in country reports, and a **data-based** measure of **trade flow** uncertainty (TFU), which captures how difficult underlying trade flows are to predict. Our main finding is that TNU is not redundant once TFU is accounted for: higher TNU is associated with weaker trade flows primarily when TFU is already elevated. We argue that TFU is useful as a state variable because it indicates how predictable underlying trade outcomes are, regardless of how extensively trade uncertainty is covered in the news. While elevated TNU became widespread in 2025, elevated TFU remained confined to relatively few countries. We show that countries with relatively low TFU appear to have adapted to rising trade policy uncertainty by shifting trade routes or front-loading shipments before trade disruptions occurred.

## Two ways to measure trade uncertainty

Understanding the disconnect between trade policy uncertainty and trade flows requires distinguishing between two measures of trade-related uncertainty. We consider a news-based measure of trade policy uncertainty (TNU) and a data-based measure of trade flow uncertainty (TFU). Our sample covers 26 countries, which together account for 77.3 percent of world GDP according to the International Monetary Fund (IMF) April 2026 World Economic Outlook projections. The panel covers monthly observations from July 1960 through May 2026.

For TNU, we use the World Trade Uncertainty Index of Ahir, Bloom, and Furceri (2022). It measures how frequently uncertainty about trade policy appears in Economist Intelligence Unit country reports. This measure follows the news-based approach to policy uncertainty of Baker, Bloom, and Davis (2016). Unlike the aggregate newspaper-based TPU index of Caldara et al. (2020), the World Trade Uncertainty Index provides comparable country-level coverage needed for our global and cross-country analysis. As a robustness check, replacing global TNU with the Caldara et al. index in the local projection produces the same qualitative state dependence at longer horizons.

For TFU, we extend the trade flow uncertainty measure developed for the United States in Londono, Ma, and Qin (2026). Following Jurado, Ludvigson, and Ng (2015), the measure captures uncertainty using the conditional volatility of forecast errors for net exports, defined as exports minus imports across goods and services categories. TFU is high when net exports are difficult to forecast even after accounting for a large set of macroeconomic and financial variables available at the time.

The distinction between trade policy uncertainty and trade flow uncertainty and their respective measures matters because greater attention to trade policy does not necessarily imply that underlying trade flows have become more uncertain.

## Lots of trade policy talk, little global trade disruption

Figure 1 illustrates the central puzzle and motivates the hypothesis that the effects of TNU on trade flows may depend on whether TFU is also elevated. The top panel shows that global news-based TNU increased considerably during 2025, while global trade continued to expand. Similar disconnects appeared before 2025, as documented in Londono, Ma, and Qin (2026). For example, during the late-2018 U.S.-China trade tensions, TNU was high, TFU was low, and world trade did not contract sharply. In contrast, during the 2007–09 global financial crisis, TNU was low, TFU was high, and world trade contracted sharply.

Figure 1. Global trade uncertainty and trade flows

Note: The top panel plots the world trade volume index published by CPB Netherlands Bureau for Economic Policy Analysis (CPB), indexed to January 2024, and global news-based TNU. Global TNU is standardized over the pre-2025 sample and shown in standard deviations from its pre-2025 mean. Vertical lines mark the August 2025 reciprocal-tariff escalation and the March 2026 disruption in the Strait of Hormuz following the escalation of the Middle East conflict. The bottom panel plots the share of countries whose TNU or TFU exceeds the 90th percentile of its historical (pre-2025) distribution. Both panels use monthly data spanning January 2024 through May 2026.

The bottom panel of the figure helps explain this disconnect by highlighting differences across countries. Although most countries experienced elevated TNU, only a small share experienced historically elevated TFU.

## Trade policy uncertainty matters more when trade flows are already uncertain

To assess whether the effects of TNU may depend on whether TFU is elevated, we aggregate the country measures into global indexes for trade flows, TNU, and TFU, and we estimate the following monthly time-series local projection:

$$\Delta^{h} y_{t+h} = \alpha_h + \beta_{L,h} TNU_t + \beta_{H,h}(TNU_t \times HighTFU_{t-1}) + \gamma_h HighTFU_{t-1} + \Theta_h^{\prime} \mathbf{C}_t + \epsilon_{t+h}\ (1)$$

$\Delta^{h} y_{t+h}$ is the outcome variable, which can be either the cumulative growth of world trade, world exports, world imports, or world industrial production between month $t$ and month $t+h$. World trade is measured as the average of the global merchandise export and import volume indexes from the World Trade Monitor, published by the CPB Netherlands Bureau for Economic Policy Analysis. Although global exports and global imports should be equal in principle, reporting and timing differences cause the two separately compiled series to differ, so we also report them separately. $TNU_t$ is the global news-based TNU, standardized over the pre-2025 sample. $HighTFU_{t-1}$ is an indicator equal to one when global data-based TFU is above its pre-2025 mean and zero otherwise. The high-TFU dummy is lagged to mitigate endogeneity concerns. $\mathbf{C}_t$ includes two lags of TNU and the current monthly growth rate of the outcome variable. Following Barnichon and Brownlees (2019), we estimate a smooth local projection in which the response coefficients vary smoothly across horizons.

Figure 2 compares the estimated response of selected macroeconomic variables to a shock to TNU in two scenarios: one in which trade-flow uncertainty is low ($\beta_{L,h}$) and another in which trade-flow uncertainty is high ($\beta_{L,h}$ + $\beta_{H,h}$). Across all four global activity measures, the estimated responses are small and statistically indistinguishable from zero when data-based TFU is low. By contrast, when TFU is high, the responses are negative and statistically significant, even keeping fixed the direct effects of TFU being high. During high-TFU periods, a one-standard-deviation increase in TNU is followed by a 1.5 percent decline in world trade at the 12-month horizon. The estimated responses in high-TFU periods are similarly negative and statistically significant for world exports, world imports, and world industrial production.

Figure 2. Responses to a rise in global news-based TNU

Note: The figure reports smooth local-projection responses to a one-standard-deviation increase in global news-based TNU. High-TFU periods have lagged global data-based TFU above its pre-2025 mean. Responses are smoothed across horizons with penalized cubic B-splines following Barnichon and Brownlees (2019). Shaded areas are 68 percent confidence intervals. In each panel, the outcomes are future growth rates of CPB world trade, exports, imports, and industrial production.

The local projection results help explain the resilience of global trade during the current episode. TNU indicates when trade policy risk is prominent, while TFU indicates whether that risk is showing up in trade flows. Our results suggest that when TFU is low, as in the current episode, the historical relationship between news-based trade uncertainty and real activity is much weaker.

## Countries experience the effects of trade policy uncertainty differently

At the global level, our results suggest that global trade policy uncertainty affects global trade primarily when TFU is elevated. The same mechanism also helps explain why countries have responded differently to the recent surge in trade policy uncertainty. Figure 3 links these cross-country differences to gross trade flows and firm-level activity. The left panel ranks countries by data-based TFU in May 2026, the latest month for which both measures are available in our analysis. At that time, news-based TNU remained elevated by historical standards for all countries. Several countries, including China, Switzerland, and the United Kingdom, had both elevated TNU and TFU. In contrast, in Japan, the Netherlands, Spain, and Chile, TNU was extremely high while TFU remained below its historical average. All other countries, including the United States, fall into the gray group, with TFU neither elevated nor unusually low. The final section returns to this cross-country divergence and examines whether adjustments in shipment timing and routing helped some countries keep TFU low.

The right panel compares gross trade flows and firm-level outcomes across high- and low-TFU countries. In countries where both measures were elevated, year-over-year growth in trade flows with the rest of the world averaged -5.7 percent in 2026Q1, and median firm capital expenditures fell by more than 16 percent. However, countries where only TNU was elevated experienced 1.0 percent trade growth and a modest increase in capital expenditure. In contrast, firm sales growth was similar across the two groups. The divergence between sales and capital expenditures suggests that uncertainty is affecting forward-looking investment decisions more than current demand.

Figure 3 helps explain the aggregate disconnect documented earlier. Although elevated TNU became widespread, the extent to which it translated into TFU differed substantially across countries. Countries where both measures were elevated experienced weaker trade growth and investment, whereas countries with high TNU but low TFU showed little evidence of a comparable deterioration.

Figure 3. Country groups, trade flows, and firm activity

Note: The left panel plots the May 2026 value of data-based TFU, standardized relative to each country's pre-2025 distribution. Red dots mark countries for which both TNU and TFU are above the 75th percentile of their historic distribution. Blue dots mark countries for which TNU is above the 75th percentile but TFU is below its pre-2025 average. Gray dots mark the remaining countries. In the right panel, trade flows are country-average year-over-year growth in imports plus exports with the rest of the world by net weight from UN Comtrade in 2026Q1, excluding mineral fuels, organic chemicals, pharmaceutical products, and precious metals. Firm capital expenditures and firm sales are median year-over-year growth across public firms from Worldscope.

## How do countries limit trade flow uncertainty?

The previous sections showed that the effects of trade policy uncertainty depend on whether TFU is elevated. The remaining question is why some countries experienced high news-based trade policy uncertainty while TFU remained low. One possible explanation is that firms adapted before uncertainty translated into actual trade disruptions. Rather than reducing trade, firms adjusted the timing and routing of shipments.

To test this explanation, we compare import growth and shipping-route adjustments between high- and low-TFU countries during two episodes of heightened TNU since 2025. To focus on the role of TFU, we hold TNU roughly constant by restricting the analysis to countries with high TNU. We estimate the following event-window specification:

$$Y_{i,t} = \alpha_i + \mu_{m(t)} + \lambda_i t + \beta Event_t + \theta (LowTFU_i \times Event_t) + \epsilon_{i,t}\ (2)$$

where $LowTFU_i$ equals one for countries in the low-TFU group and zero for countries in the high-TFU group. $Event_t$ is an event indicator, defined separately for each exercise below. In this specification, $\theta$ measures the difference in adjustment between low- and high-TFU countries during the event window.

We consider two events. First, we examine how countries differed in the extent to which they front-loaded shipments and inventories ahead of the reciprocal tariff announcements in April 2025. In this case, the dependent variable $Y_{i,t}$ is monthly quarter-over-quarter log growth in imports from UN Comtrade. We aggregate partner-by-HS6 product-level trade data to the country-month level. For this exercise, $Event_t$ equals one from January through March 2025, immediately preceding the so-called "Liberation Day." Second, we examine whether countries adjusted their shipping routes differently in response to the Strait of Hormuz disruption following the escalation of the Middle East conflict in March 2026. In this case, $Y_{i,t}$ is a within-country measure of the reallocation of container ship visits across ports relative to the previous month. For each country-month, we calculate every port's share of national container-ship visits and take one-half of the sum of the absolute month-to-month changes in those shares. This measure is zero if the same ports receive the same shares of visits and rises as visits shift across ports. In this case, $Event_t$ equals one from March through May 2026.

Table 1 reports the regression estimates. The estimated differences between high- and low-TFU countries are both statistically significant and economically meaningful. Among countries with high TNU, those with low TFU had significantly greater front-loading before the April 2 tariff announcement, with broad-goods import growth 10.5 percentage points higher in the first quarter of 2025 than in high-TFU countries. Low-TFU countries also adjusted shipping routes more than their high-TFU counterparts after the March 2026 Strait of Hormuz disruption. Their shipping-route adjustment measure increased by 1.3 standard deviations more than in high-TFU countries. These results suggest that, for some countries, trade risks were partly absorbed through adjustments in the timing and routing of shipments, helping contain TFU despite elevated TNU.

Table 1: Adjustment among high-TNU countries

| Term or statistic | (1) Import growth | (2) Import growth | (3) Shipping adjustment | (4) Shipping adjustment |
|----|----|----|----|----|
| Pre-tariff announcement | 1.40 | -4.53 |   |   |
| Pre-tariff announcement — t-statistic | (0.35) | (-0.95) |   |   |
| Low TFU × pre-tariff announcement |   | 10.54** |   |   |
| Low TFU × pre-tariff announcement — t-statistic |   | (2.21) |   |   |
| Post-Hormuz |   |   | 0.17 | -0.68*** |
| Post-Hormuz — t-statistic |   |   | (0.53) | (-4.82) |
| Low TFU × post-Hormuz |   |   |   | 1.35*** |
| Low TFU × post-Hormuz — t-statistic |   |   |   | (3.51) |
| Country fixed effects | Yes | Yes | Yes | Yes |
| Month fixed effects | Yes | Yes | Yes | Yes |
| Country linear trends | Yes | Yes | Yes | Yes |
| Observations | 416 | 416 | 1,170 | 1,170 |

Note: Columns (1) and (2) use monthly quarter-over-quarter log growth in imports, excluding mineral fuels, organic chemicals, pharmaceutical products, and precious metals. Columns (3) and (4) use a standardized measure of within-country reallocation in container ship visits across ports relative to the previous month. This measure is obtained from IMF PortWatch Daily Ports data. In columns (1) and (2), $Event_t$ is "Pre-tariff announcement" which equals one from January through March 2025. In columns (3) and (4), $Event_t$ is "Post-Hormuz", which equals one from March through May 2026. In all specifications, we include country fixed effects, month fixed effects, and country-specific linear trends. Standard errors are clustered by country. t-statistics, based on standard errors clustered by country, are reported in parentheses. *, **, and *** indicate significance at the 10, 5, and 1 percent levels, respectively.

## Main takeaways

Trade policy uncertainty, measured here by TNU, and trade flow uncertainty, measured here by TFU, are conceptually different. Public discussion of tariffs and trade policy can intensify without leading to widespread declines in global trade if firms know how to organize production, source inputs, and reach customers. What matters more for trade is whether policy uncertainty translates into uncertainty about underlying trade flows.

Our results suggest that this translation from policy uncertainty into trade flow uncertainty is neither automatic nor uniform across countries. Firms appear to be able to absorb some of the effects of heightened trade policy uncertainty by adapting their behavior—for example, by front-loading shipments or adjusting trade routes—thereby limiting disruptions to trade flows and investment. Countries that made these adjustments appear to have been less affected by heightened trade policy uncertainty.

These findings highlight the complementary information provided by different measures of trade uncertainty. News-based indicators provide a timely signal of changes in the trade policy environment, while measures of trade flow uncertainty help assess whether those developments are translating into disruptions in underlying trade activity. Considering both measures together can therefore provide a more complete assessment of global trade risks and resilience.

## Notes

The analysis and conclusions set forth are those of the authors and do not indicate concurrence by other members of the research staff or the Board of Governors.

AI-related goods contributed disproportionately to recent trade growth, but they do not by themselves explain the resilience of global trade. De Soyres et al. (2026) document that non-AI sectors also supported trade, including through China's expansion in non-U.S. markets, and Kose, Mulabdic, and Shi (2026) find that non-AI imports grew 6.5 percent year over year, on average, in 2025.

The countries are Australia, Austria, Belgium, Brazil, Canada, Chile, China, Colombia, France, Germany, Greece, Hungary, Ireland, Israel, Italy, Japan, Mexico, Netherlands, Poland, South Korea, Spain, Sweden, Switzerland, Turkey, United Kingdom, and United States.

To check whether these country groups simply reflect tariff levels, we construct country-level tariff exposure using product-level applied most-favored-nation rates from WTO data, weighted by bilateral trade with the United States. The cross-country ranking of tariff exposure as of May 2026 does not align with the TFU ranking in the figure, indicating that the results are not driven simply by differences in current tariff exposure.

We exclude mineral fuels, organic chemicals, pharmaceutical products, and precious metals, four product chapters that account for unusually large one-off movements in early 2025.
