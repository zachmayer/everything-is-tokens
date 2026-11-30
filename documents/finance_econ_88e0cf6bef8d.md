---
url: https://www.federalreserve.gov/econres/notes/feds-notes/a-common-pattern-behind-diverging-fortunes-u-s-tariffs-and-exports-from-canada-and-mexico-20261109.html
published: 2026-11-09T17:30:00+00:00
source: econ
domain: finance
license: public-domain
---

# A Common Pattern behind Diverging Fortunes: U.S. Tariffs and Exports from Canada and Mexico

The 2025 U.S. tariff increases were followed by sharply different export outcomes in Canada and Mexico. Comparing the 12 months ending in April 2026 with calendar year 2024, Canadian goods exports to the United States fell about 10 percent, while Mexican exports rose about 16 percent, even though Mexico faced a higher average tariff exposure (figure 1). Do these contrasting outcomes mean that tariffs mattered for Canada but had little effect on Mexico, even though both economies depend heavily on the U.S. market? To answer this question, we look beneath the aggregates and ask whether more-exposed Canadian and Mexican sectors lost ground relative to less-exposed sectors after the 2025 tariff increases, and whether that weakness was greater in the U.S. market than elsewhere.

Figure 1. Divergent aggregate exports and tariff exposure

Note: The left panel shows exports to the United States summed across two-digit Harmonized System (HS) sectors, as trailing 12-month sums indexed to the 2024 calendar-year total (= 100); the last observation is April 2026. The right panel shows the effective tariff rate (ETR) by country. The ETRs are a June 2026 update of the Eck et al. (2026) estimates, supplied by the authors, and apply announced tariff rates and exemptions as of that date to a fixed 2024 U.S. import basket; applied rates were near zero before 2025 under the USMCA.

Source: Haver Analytics; UN Comtrade; Eck et al. (2026); authors' calculations.

In this note, we find a common pattern beneath the divergent totals. Within each country, sectors facing greater tariff exposure experienced weaker exports to the United States after March 2025, when the United States first imposed a 25 percent blanket tariff on imports from Canada and Mexico, which we take as the onset of the tariff shock. Exemptions for goods that comply with the United States–Mexico–Canada Agreement (USMCA) and product-specific tariffs on metals and vehicles left sectors with very different exposure to the new tariffs. A 10 percentage point difference in exposure between more-exposed and less-exposed sectors is associated with roughly 5 percent weaker exports in Canada and 12 percent weaker exports in Mexico. The larger estimated response for Mexico suggests that a given tariff increase weighed more heavily on Mexico's exposed sectors, which also face higher tariffs on average and its exposure is higher and spread across more sectors. However, the difference between the two estimates is not statistically significant. Canada's response is concentrated in steel, aluminum, and copper, the sectors facing the metals tariffs; Mexico's is broader. The same pattern appears when we compare each sector's exports to the United States with its exports to other markets, where tariffs were largely unchanged: for Mexico, a 10 percentage point difference in exposure is associated with about 11 percent weaker exports to the United States relative to exports elsewhere, while Canada's estimate is negative but imprecise. Finally, despite this sectoral weakness, Mexico's exports were resilient in aggregate, reflecting a concentrated surge in machinery exports to the United States, a sector with below-average tariff exposure, rather than strength across its export basket.

## Tariff exposure at the sector level

The country-level effective tariff rate already accounts for USMCA exemptions and compliance, but as a single average it conceals how unevenly the new tariffs fall across North American exporters. Because USMCA-compliant goods are exempt, much of bilateral trade carries little or no tariff, while the product-specific tariffs on metals, which carry no USMCA exemption, and on vehicles leave a few sectors far more exposed than the average suggests. Because tariffs passed through almost fully to U.S. import prices and reduced imports of the targeted goods in the 2018 episode (Amiti, Redding, and Weinstein 2019), this variation across sectors is where any effect on exports should most clearly show up. We therefore compare sectors within each country rather than the country-level rates.

Our exposure measure is the sectoral effective tariff rate (ETR) constructed by Eck et al. (2026) for each two-digit HS sector. The ETR applies announced tariffs and exemptions to fixed 2024 U.S. import-value weights, so it does not move mechanically with later shifts in trade composition. Weighted by 2024 U.S. import shares, it averages 5.4 percent for Canada and 8.0 percent for Mexico (figure 1). Exposure is concentrated. Iron and steel, steel products, copper, and aluminum (HS 72 to 74 and 76) face the sectoral metals tariffs, which carry no USMCA exemption, and have ETRs of 25 to 48 percent; vehicles (HS 87) have ETRs of 10.5 percent for Canada and 17.6 for Mexico; and more than half of the sectors in each country have ETRs below 1 percent.

We estimate the following pooled difference-in-differences regression:

$$\ln X_{cit} = \alpha_{ci} + \tau_{ct} + \beta\,\left(\mathrm{ETR}_i \times \mathrm{Post}_t\right) + \varepsilon_{cit},$$

where $X_{cit}$ denotes exports of sector $i$ from country $c$ to the United States in month $t$, $\mathrm{ETR}_i$ is sector $i$'s effective tariff rate in percentage points, and $\mathrm{Post}_t$ equals one from March 2025 onward. The country-by-sector fixed effects $\alpha_{ci}$ absorb persistent differences in export levels across sectors, and the country-by-month fixed effects $\tau_{ct}$ absorb shocks that hit all of a country's sectors in a given month, such as aggregate U.S. demand, exchange-rate movements, and seasonality. The coefficient of interest, $\beta$, measures the percent change in a sector's exports after March 2025 associated with each additional percentage point of tariff exposure, so $10 \times \beta$ is approximately the percent change in exports associated with a 10 percentage point higher tariff rate. Because applied rates were near zero before 2025, a sector's ETR is effectively the size of the tariff increase it faced, and because the specification is linear, the estimate is the same whether those 10 points are added to a low or a high tariff. The country-by-month fixed effects absorb anything that moved all of a country's exports together, so $\beta$ is identified from differences across sectors within a country and does not measure the effect of tariffs on a country's total exports.

## Higher tariff exposure is associated with weaker exports

Table 1 reports estimates of $\beta$ from the pooled regression and from the separate country regressions. In the baseline (row 1), exports to the United States weakened more in sectors with greater tariff exposure after March 2025: a sector with 10 percentage points more exposure saw about 7.4 percent weaker exports than a less-exposed sector, relative to their pre-tariff relationship. The country-specific estimates are 4.9 percent for Canada and 11.8 percent for Mexico. Mexico's point estimate is more than twice Canada's, but the difference between the two is not statistically significant (p = 0.23).

Table 1. Export response to 10 percentage points more tariff exposure

| Specification | Canada | Mexico | Pooled |
|----|----|----|----|
| 1. Baseline monthly panel | −4.9** | −11.8** | −7.4*** |
| 2. With sector U.S. industrial production | −5.9*** | −10.6** | −7.5*** |
| 3. With relevant commodity prices | −5.7** | −11.6** | — |
| 4. Sample begins in 2023 | −5.4** | −12.3** | — |
| 5. Sample begins in 2024 | −4.7** | −11.5** | — |
| 6. Excluding November 2024 to February 2025 | −5.2** | −12.1** | −7.6*** |
| 7. Excluding metals chapters (HS 72 to 74, 76) | 2.5 | −11.6* | −7.9 |
| 8. With sector U.S. imports from third countries | −5.5*** | −5.1* | −6.0*** |
| 9. Exports to the U.S. relative to other destinations | −6.8 | −11.2*** | −8.4*** |

Note: Entries are approximate percent differences in exports to the United States associated with 10 percentage points more tariff exposure after March 2025 (10 × β). Country columns are separate regressions with sector and month fixed effects; the pooled column imposes a common slope with country-sector and country-month fixed effects. Monthly data begin in January 2022 except where noted otherwise and end in April 2026 for Canada and May 2026 for Mexico, except in row 9, where the UN Comtrade data run through July 2026 for Canada and June 2026 for Mexico; pooled regressions use the months common to both countries; regressions use 2024 export weights, with standard errors clustered by sector (country columns) or country-sector (pooled). Controls can change sample coverage. *** p < 0.01, ** p < 0.05, * p < 0.10.

Source: Haver Analytics; UN Comtrade; Eck et al. (2026); authors' calculations.

The estimates barely move when we add sector-level U.S. industrial production as a control for sector demand (row 2), add the commodity prices relevant to each sector (row 3), start the sample in 2023 or 2024 (rows 4 and 5), or drop the four months before the onset of tariffs, when exporters front-loaded shipments ahead of the expected tariffs (row 6). The commodity-price control matters most for Canada, where energy and metals prices can move export values independently of shipments.

Row 7 shows where the response comes from. Dropping the four metals sectors leaves Mexico's estimate essentially unchanged, at −11.6 percent, while Canada's estimate becomes small, positive, and statistically insignificant. Canada's estimated response is therefore concentrated in metals: outside those chapters, Canadian exposure is low except for vehicles, so there is little variation left to identify an effect. Mexico's exposure extends beyond metals, notably to vehicles, and its response is correspondingly broader. The pooled estimate without the metals chapters is similar in size but statistically insignificant.

Noting that industrial production (row 2) is an imperfect demand measure, since it may itself respond to trade policy, we next include a second demand control, U.S. imports of the same sector from third countries. These cover every sector, and the pooled estimate remains negative and significant with it, at −6.0 percent (row 8). Canada's estimate is essentially unchanged, but Mexico's estimated response shrinks in magnitude from −11.8 to −5.1 percent. This control is not a clean measure of demand, however. If U.S. buyers replaced Mexican suppliers with third-country suppliers in tariff-exposed sectors, third-country imports rose in precisely those sectors, and conditioning on them absorbs part of the tariff response. The attenuation for Mexico is therefore consistent with supplier switching, although the regression alone cannot separate that from an omitted demand shock. Motivated by these observations, we next ask whether the weakness is specific to the U.S. market.

To do so, row 9 compares each sector's exports to the United States with its exports to other destinations, using UN Comtrade data for both, and asks whether relative exports to the United States also deteriorated more in tariff-exposed sectors. This triple-difference specification, details of which are presented in the appendix, adds sector-by-month fixed effects, which absorb shocks common to a sector across destinations, such as a global slowdown in that sector. Canada's estimate is negative, at −6.8 percent per 10 percentage points of exposure, but statistically insignificant, and the pooled estimate is −8.4 percent. For Mexico, the estimated weakness in relative exports, −11.2 percent per 10 percentage points of exposure, is close to the baseline estimate in row 1. Exposed Mexican sectors therefore lost ground in the U.S. market specifically, not across all of their export destinations.

## The weakness emerged only after the tariffs

The estimates in table 1 average the response over the whole post-tariff period. Figure 2 traces it month by month. For each country, we return to the baseline specification and replace the single post-tariff interaction with a separate interaction for each month, keeping the same fixed effects, weights, and clustering. Each point measures the export differential associated with 10 percentage points more exposure, relative to the average of the months before March 2025; a value of −10 means that exports in a sector with 10 percentage points more exposure were roughly 10 percent weaker, relative to less-exposed sectors, than in a typical pre-tariff month. If the tariffs drove the sectoral weakness, the differential should be flat before March 2025 and turn negative afterward.

Figure 2. Export responses by tariff exposure

Note: Monthly coefficients for a 10 percentage point difference in ETR, relative to the average of the pre-onset months (January 2022 to February 2025). Country regressions include sector and month fixed effects and 2024 export weights. Shading denotes 95 percent confidence intervals, clustered by sector. Both panels use the same vertical scale. The appendix gives the full specification.

Source: Haver Analytics; Eck et al. (2026); authors' calculations.

The figure shows this pattern. Before March 2025, the differential hovers around zero in both countries, and tests do not detect a linear pre-trend over the preceding three years (p = 0.91 for Canada and 0.83 for Mexico). After March 2025, Mexico's differential turns increasingly negative, reaching about −18 percent by spring 2026, while Canada's deterioration appears later and is less precisely estimated. The monthly version of the destination comparison shows the same pattern: exports to the United States relative to other destinations weaken in exposed sectors only after March 2025, with no detectable pre-trend, although those estimates are less precise (appendix figure A1). The timing is consistent with tariff-related weakening. A causal reading still requires that export growth would not have shifted with exposure for other reasons, such as sector-specific shocks that happened to coincide with the tariffs.

## Why Mexican aggregate exports remained strong

The sectoral-level regressions suggest that Mexico's more tariff-exposed sectors performed poorly, even as its aggregate exports grew strongly (figure 1). To reconcile the two, figure 3 decomposes the change in each country's exports to the United States between calendar year 2024 and the 12 months from May 2025 to April 2026 into sector contributions, each equal to the sector's 2024 export share multiplied by its growth rate.

Figure 3. Sector contributions to aggregate export growth

Note: Change in exports to the United States, May 2025–April 2026 compared with calendar year 2024. Selected large contributors are shown separately; all other sectors are combined and calculated as the total minus the displayed contributions. Totals are shown in gray.

Source: Haver Analytics; authors' calculations.

In Mexico, machinery (HS 84), a broad category that includes computers and servers, contributes 17.3 percentage points, more than the entire 15.6 percent increase in aggregate exports. Nearly all of this surge is computers and related units (HS 8471): in U.S. import data, these rose from $48 billion in 2024 to $106 billion in the 12 months through April 2026, accounting for 96 percent of the increase in machinery imports from Mexico. The surge is tied to U.S. investment in data centers for artificial intelligence. The servers are assembled in Mexico largely from imported Asian components, so the domestic value added is small relative to the gross export value. Vehicles subtract 2.4 percentage points and electrical machinery adds 1.2 percentage points. Excluding machinery, Mexican exports fall about 2 percent, and the median sector's exports fall 5.2 percent.

In Canada, mineral fuels and vehicles together account for 5 percentage points of the 10.5 percent decline, and the remaining sectors as a group account for most of the rest. The median sector's exports fall 6.4 percent, so the weakness is broad.

Mexico's aggregate strength therefore rests on one sector. It coexists with declines in most sectors and with weaker performance in the sectors facing higher tariff exposure. The decomposition establishes this concentration; it does not say whether the machinery boom will persist.

## Implications for interpreting North American trade

Canada's export decline and Mexico's increase mask a common pattern: within each country, sectors facing greater tariff exposure saw weaker exports to the United States. For Mexico, exposed sectors weakened in the U.S. market relative to other destinations, and the aggregate increase rests on machinery. Strong headline growth can therefore coexist with and mask pressure on exposed industries. Conversely, Canada's headline decline is broad across sectors, and only part of it can be tied to differences in tariff exposure, which is concentrated in metals. These patterns matter for the United States as well. The exposed sectors include those supplying steel, aluminum, copper, and vehicles and parts to U.S. manufacturers, and Mexico's server exports are the import side of U.S. investment in data centers.

The estimates describe relative changes in sectoral export values, not the aggregate effect of tariffs on trade or GDP, which also depends on price changes, imported inputs, sales to other markets, and broader demand responses. Some of these adjustments are under way but slow: the Bank of Canada (2026) reports that Canadian businesses continue to seek export markets outside the United States and to reduce their reliance on U.S. inputs. Monitoring sectoral breadth and export destinations alongside the totals gives a fuller picture of how North American trade is adjusting.

## Notes

In 2024, the United States took 82 percent of Mexico's and 73 percent of Canada's goods exports, more than double the share for any other economy. These shipments equaled 27 percent of Mexican GDP and 18 percent of Canadian GDP.

As a check, we also estimate the same specification with the realized effective tariff rate (RETR), which is calculated as duties paid divided by the customs value of imports. The response remains negative and significant but larger in magnitude, particularly for Mexico. We do not read this as independent confirmation, since realized duties partly reflect firms' own response to tariffs rather than predetermined exposure.

These results strengthen the evidence of U.S.-specific weakness in Mexico's more-exposed sectors. They do not establish that exports elsewhere increased or that tariffs caused the entire baseline response: other U.S.-specific sectoral shocks could contribute, and rest-of-world exports may themselves respond to U.S. policy. Fajgelbaum et al. (2024) show that the U.S.–China trade war changed export opportunities beyond the directly affected destinations, so other markets need not be an unaffected control group.
