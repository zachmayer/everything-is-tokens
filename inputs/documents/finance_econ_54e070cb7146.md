---
url: https://www.federalreserve.gov/econres/notes/feds-notes/the-surprising-stability-of-hedge-fund-repo-haircuts-20261125.html
published: 2026-11-25T20:45:00+00:00
source: econ
domain: finance
license: public-domain
---

# The Surprising Stability of Hedge Fund Repo Haircuts

## 1. Introduction

Haircuts are a primary way cash lenders in the $12 trillion U.S. repo market protect themselves against losses if a borrower defaults. Haircuts in the Treasury repo market have drawn growing attention from policymakers and researchers since March 2020, particularly in the dealer-to-customer segment, such as dealers lending to hedge funds, where zero haircuts are common (Hempel et al. (2023)). A prominent concern is that haircuts are procyclical: too low in normal times, allowing leverage to build, and prone to rising sharply under stress, amplifying it. This concern has been cited as one motivation behind the SEC's mandate to centrally clear Treasury repo (Gensler (2022, 2023)), and has also shaped discussions of central clearing abroad (Breeden (2025); Bank of England (2025)). Proponents argue that expanded central clearing will improve margining practices as more trades move under the central counterparty's margining rules.

In this note, we construct a novel dataset of transaction-level haircuts in the dealer-to-client segment of the centrally cleared bilateral repo market. Using a novel technique, haircuts are inferred from the cash and collateral legs of each trade. Our series spans November 2019 – September 2026, considerably longer than any other transaction-level data on bilateral Treasury repo, and challenges two assumptions implicit in the policy debate. First, prior policy debate suggests that central clearing may increase haircuts as dealers are passing through the margins required by the Central Clearing Counterparty to their clients, while our research shows that central clearing does not appear to have an effect on haircuts. We do not test what economic forces prevent central clearing from having an effect on haircuts to end-users, but there are several reasons why this may be the case including dealers wanting to attract customers in this market segment to improve their balance sheet netting or due to increased market competition in this segment. Second, haircuts in this market are not procyclical, including during March 2020, suggesting that rising repo haircuts played a limited role in amplifying stress relative to other channels, such as futures margins.

These findings do not imply that central clearing lacks benefits. Rather, they suggest the benefits are likely to come through channels other than client margining. Similarly, efforts to understand how stress is amplified in Treasury markets may be better directed at futures margins and dealer intermediation capacity than at repo haircuts.

## 2. Sponsored repo and why it matters

Through repo markets, dealers trade with each other as well as with clients like hedge funds and money market funds (MMFs). In the US, the primary central counterparty (CCP) currently active in repo is the Fixed Income Clearing Corporation (FICC), which has over 250 direct members. Roughly 37% of the repo market is centrally cleared (Cenicola & Garriott (2026)), which can then be split into two segments: (i) inter-dealer, where two CCP member firms trade with each other (usually blind-brokered), and (ii) sponsored repo, where dealers bring their bilaterally negotiated trades with clients into the CCP. **Figure 1** presents a stylized diagram of sponsored repo, with money market funds as the primary sponsored lenders and hedge funds as the primary sponsored borrowers. Dealers sit in the middle, using the inter-dealer brokered (IDB) segment as needed, and ultimately novate all their centrally cleared trades to the CCP. Though the majority of inter-dealer trades are already centrally cleared, many dealer to client trades are not.

Figure 1. Stylized Diagram of Sponsored Repo

Source: Authors' analysis.

Sponsored repo is an arrangement where dealers or banks who are members of a CCP can bring their repo trades with non-member clients onto the CCP. This sponsorship of non-member clients poses both costs and benefits to member firms: bringing client trades onto the CCP offers dealers the opportunity to novate trades, which allows them to net down their gross repo exposures for the purpose of balance sheet calculations. In exchange, the CCP charges members margin to protect both the CCP and the member's sponsored clients. Margins in sponsored repo are charged on a gross basis, so that a sponsored borrowing trade with one counterparty will not offset a sponsored lending trade with a different counterparty, even on the same CUSIP (Copeland and Kahn, 2024). However, the CCP does not guarantee the performance of the sponsored client, leaving counterparty risk management to the member firms. As a result, members may use haircuts to protect themselves against the default of their counterparties, just as in non-centrally cleared repo.

Anecdotally, hedge funds and other sponsored market participants appear indifferent between sponsored repo and non-centrally cleared repo at a given rate and haircut. Most of the largest hedge funds have sponsored arrangements at FICC and many money market funds do as well, so that operational costs are also minimal for these entities. On the other hand, dealers may have a preference for operating in cleared markets to manage their balance sheet and regulatory ratios or in non-centrally cleared repo to reduce their capital costs. Therefore, assuming hedge funds and money market funds have limited market power, dealers may be able to offer similar terms in both segments and retain the choice of which segment to use for clearing. This is consistent with our results below that show that haircut terms are essentially the same between the two venues.

Over the past five years, US repo market participants have steadily built out more sponsored relationships in response to the SEC's central clearing rule, which will require a substantial share of Treasury repo to be executed through a CCP. The final rule effectively mandates the use of central clearing, including sponsored repo, for most Treasury repo transactions. Sponsored repo volumes have grown by $2.3 trillion (414%) over the past five years and thus represent roughly 26% of the total US Treasury repo market.

Our focus is on sponsored repo because it is the only segment through which historical data is available on haircuts for a wide variety of counterparties, including both lenders like MMFs and riskier borrowers like hedge funds. While data on non-centrally cleared repo has only recently become available, cleared repo data covers both the recent past and times of more extreme stress such as March 2020. Thus, it is helpful both for assessing counterparty risk management within clearing and for examining cyclicality in haircuts.

## 3. Data and transaction-level haircut measurement

Transaction-level haircuts for centrally cleared trades are not directly reported in the data. To estimate haircuts, we draw on two types of trades from November 2019 to September 2026: IDB and sponsored. The IDB trades are an ideal control group, as they capture inter-dealer trades where the two counterparties are anonymous to each other, there is no direct counterparty credit risk, and they are traded with zero haircut. Our approach to estimating haircuts is based on matching sponsored trades to IDB trades using matched CUSIPs and narrow intraday time windows and then measuring the haircuts of the sponsored trades. We restrict our focus to FICC's DVP Service, which is by far the larger of the two major segments of centrally cleared repo, and the only one where specific-CUSIP repo transactions occur.

Our analysis relies on several features of the OFR's centrally cleared repo data collection, in which FICC is the sole covered reporter to date. First, all repo transactions in the data offer precise timestamps of when the trade was transacted. Second, the data provide unmasked identities of several key players: the cash borrower, the cash lender, the direct clearing member, and the broker (if brokered). Third, the data report both a cash amount and a securities amount for each transaction.

#### Haircut Measurement

For each sponsored repo trade $i$ on CUSIP $j$ at time $t$, we calculate the haircut $h_{i,j,t}$ using the following formula:

$$h_{i,j,t}=\left(\frac{P_{j,t}^{IDB}}{P_{i,j,t}}-1\right)\times 100\%$$

where $P_{i,j,t}$ is the implied securities price of CUSIP $j$ in sponsored trade $i$ at time $t$, and $P_{j,t}^{IDB}$ is the implied securities price of CUSIP $j$ in recent brokered trades within 15 minutes of time $t$. The implied prices are calculated as follows:

$$P_{i,j,t}=100\times \frac{C_{i,j,t}}{S_{i,j,t}}$$

where $C_{i,j,t}$ is the starting leg cash amount for trade $i$ on CUSIP $j$ at time $t$, and $S_{i,j,t}$ is the securities quantity for trade $i$ on CUSIP $j$ at time $t$.

There are two key institutional details which are crucial to our identification strategy. First, the underlying securities prices are obtained in a consistent manner across all trades, since the data are reported by a single reporter (FICC). Second, the relationship between the cash and securities value for any given trade only reflects haircut practices agreed to between the two counterparties, as the FICC margining is done at portfolio level (FICC (2026)).

We make use of three sectors: dealers (FICC members), money market funds (MMFs) and hedge funds (HFs). We use the FICC member list and hand-match market participants to their types using their reported legal names in each transaction.

**Table 1** provides a transaction-level decomposition of our total sample (November 2019 to September 2026) and the daily average of sponsored DVP trades during the fourth quarter of 2025. As shown in the table, daily average DVP repo for this time period was $3.5 trillion in transaction volume, comprised of $1.6 trillion in IDB trades and $1.9 trillion in sponsored trades. More notably, HF repo borrowing represented 27% of the average daily transaction volume in this market, and approximately 50% of the total sponsored market. As mentioned above, our method for estimating transaction-level sponsored haircuts requires each sponsored repo trade to be matched with an IDB trade on the same CUSIP within a 15-minute time window. Despite this narrow window, we are able to match 45% of all MMF and HF sponsored trades on a volume-weighted basis (58% of HF borrowing and 26% of MMF lending). These matched trades comprise the sample we use for our haircut analysis.

Table 1. Summary statistics on sponsored repo (DVP) trading

| Category | Number of trades | Volume of trades (trillions of dollars) | Percent of total trades | Percent of total volume | Average number of daily trades, -2025:Q4 | Average volume of daily trades, 2025Q4 (billions of dollars) | Percent of average total daily trades, 2025:Q4 | Percent of average total daily volume, 2025:Q4 |
|----|----|----|----|----|----|----|----|----|
| Brokered | 40,989,571 | 1,750.57 | 55.15 | 56.47 | 37,585 | 1,631.75 | 44.24 | 44.58 |
| MMF Lending | 9,605,094 | 438.74 | 12.92 | 14.15 | 11,398 | 528.56 | 13.42 | 14.44 |
| HF Lending | 2,090,185 | 77.73 | 2.81 | 2.51 | 2,967 | 114.1 | 3.49 | 3.12 |
| HF Borrowing | 11,767,685 | 522.44 | 15.83 | 16.85 | 22,242 | 1,010.72 | 26.18 | 27.62 |
| Other | 9,876,011 | 310.34 | 13.29 | 10.01 | 10,767 | 374.78 | 12.67 | 10.24 |
| Total | 74,328,541 | 3,099.82 | 100 | 100 | 84,958 | 3,659.91 | 100 | 100 |

Source: OFR Cleared Repo Collection, authors' analysis.

## 4. Haircuts in centrally cleared repos and their cross-sectional heterogeneity

Our main results are plotted in **Figure 2**, which captures the daily time series of volume-weighted median haircuts for special repos from November 2019 to September 2026 . The results suggest that haircuts in sponsored repo are nearly identical to haircuts in non-centrally cleared bilateral repo across both sides of the market, with MMF's sponsored repo haircut close to 2%, the average haircut in non-centrally cleared tri-party markets, and HF sponsored lending and borrowing transaction haircuts close to 0 percent, the average haircuts in non-centrally cleared bilateral repo (NCCBR).

Figure 2. Daily Volume-Weighted Median Haircuts by the sponsored end-user type

Note: Haircuts are calculated using a 15-minute rolling window. Shaded window in March 2020 indicates the acute COVID-19 crisis period.

Sources: OFR Cleared Repo Collection, authors' analysis.

On one side, MMFs' sponsored lending transactions (black) are tightly bunched around a 2% haircut, with little time-series variation. Rounded to the nearest 0.5%, about 80% of the MMF lending has a 2.0% haircut. This closely matches the non-centrally cleared tri-party market, where data from the New York Fed's Tri-party Statistics show haircuts are almost universally exactly 2%. The remaining 20% likely reflects variation in Treasury prices within the 15-minute window, which can still affect results. Indeed, in Figure 3, panel A, we show very little dispersion across trade-level haircuts. The prevalence of 2% haircuts likely reflects MMFs' requirements under SEC regulation that MMFs' repo transactions be fully collateralized, inclusive of costs incurred in selling the Treasury, in order to be treated as an investment in the underlying securities.

Figure 3. Transaction-Level Haircut Distributions in Sponsored DVP Repo

Source: OFR Cleared Repo Collection.

However, in sponsored repo this requirement has an unintended consequence since it results in "double margining": the dealer not only has to pay margin to FICC but also has to deliver the 2% haircut to the MMF lender. This has been cited as a non-trivial cost of sponsored repo by market participants and has resulted in the introduction of FICC's collateral-in-lieu model which is designed to significantly reduce the capital requirements associated with borrowing from MMFs.

On the other side of the market, hedge funds exhibit a very different haircut pattern. HFs' sponsored borrowing transactions (blue) hovered around 0.5% in 2020 and then gradually shifted down to near-zero levels since end 2021. We further break down this result in the Panel C histogram of **Figure 3**, where we measure the cross-sectional heterogeneity of haircuts pre- and post- 2022. The distribution of haircuts after 2022 closely resembles results in Hempel et al. (2023) and subsequent work in Cenicola et al. (2026) and Hermes et al. (2025) that showed most haircuts in non-centrally cleared bilateral repo (NCCBR) are zero. However, the distribution prior to 2022 suggests a mixture of zero haircuts and haircuts around 2%. In a forthcoming FEDS note we investigate the contributing factors of the observed gradual decline in hedge funds' sponsored borrowing haircuts.

As for hedge funds sponsored *lending* transactions (red), they are also pinned near zero (and often slightly negative), consistent with the notion that negative haircuts can implicitly offer protection to cash *borrowers* (Kahn & McCormick (2025)). As shown in Panel B of **Figure 3**, there is little variation in the cross-section pre- and post- 2022, with bunching at 0%. This is again consistent with evidence on haircuts in NCCBR.

In combination, these results suggest that dealers set haircuts in sponsored repo at very similar levels to haircuts in non-centrally cleared markets, making the customers indifferent on this contract feature between the two venues. It should be noted that these facts are not enough to establish whether haircuts are proportionate to the counterparty risk taken on by the dealer in these transactions. The riskiness of these transactions is difficult to assess, especially without access to the dealers' full book, and there may be margin collected in ways other than haircuts. However, the evidence suggests that haircuts are not used differently in these two segments. From a risk management perspective, the risk faced by the dealer in both centrally cleared and sponsored transactions is similar. But similar haircuts in both segments suggests that dealers do not pass through the gross margin charged by FICC to their customers in sponsored repo (e.g., Copeland and Kahn, 2024). Without a direct pass through of FICC margin charges on the dealer to sponsored entities, it is not clear that increased central clearing will necessarily result in higher margin charges to customers.

## 5. Cyclicality of repo haircuts

One advantage of the longer time series we construct from sponsored repos is the ability to measure the potential procyclicality of haircuts in centrally cleared repo, with a focus on the March 2020 Treasury market stress. Procyclical haircuts are often cited as a potential source of stress, in a literature stemming back to Brunnermeier and Pederson (2009). A frequent concern is that low margins in good times allow risks to build up that then lead to margins having to rise more in bad times, accelerating losses. Indeed, several studies have highlighted how margin increases contributed to deleveraging of hedge funds in March 2020 (e.g., Schrimpf et al. (2020)). Haircuts are but one of the ways that hedge fund trades are margined, for instance margin is collected on futures and dealers may collect additional margin from hedge funds on a portfolio basis. However, some papers have suggested that repo haircuts increased significantly during March 2020 (e.g., Bejarano et al. (2025)).

Our transaction-level series tells a different story. Haircuts in sponsored repo show no meaningful response to the March 2020 stress, often called "dash for cash" due to the massive investor sell off of sovereign bonds and other safe assets to hoard cash-like instruments. **Figure 4** shows that haircuts were fairly level throughout 2020, and only began decreasing in 2021. Moreover, as both rates and volatility rose in 2022, haircuts for hedge funds did not meaningfully rise. In two other episodes of high market volatility for Treasury markets such as the failure of the SVB bank in 2023 and he announcement of US reciprocal tariffs, there were no notable effects on haircuts, as can be seen in Figure 4. Instead, throughout these periods haircuts seem to be fairly constant.

Figure 4. Hedge Fund borrowing haircuts and the Treasury market

Source: Authors' calculations for haircuts, MOVE Index from Bloomberg and Treasury yields retrieved from FRED.

Note: Haircuts are calculating using a 15-minute rolling window. The MOVE index measures the expected implied volatility in the U.S. Treasury bond market.

This does not imply that all risk management practices were unchanged during March 2020. Margins on Treasury futures rose precipitously, and dealers may have taken other measures to protect themselves from counterparty risk. But contractual repo haircuts did not move in the segment we can clearly quantify. The stability of sponsored repo haircuts is also consistent with the well-documented stability of 2% haircuts in tri-party Treasury repo during the same episode. Taken together, these results suggest that haircut practices are a stable contractual repo feature and are less likely to change with market conditions.

## Conclusion

The SEC's central clearing mandate will require that dealers move most of their Treasury repo transactions into central clearing. For many customers, sponsored repo will be the primary means of access. However, the margin on sponsored trades is set bilaterally between the clearing member and customer, and central clearing alone is unlikely to change the existing margin practices. Our note confirms this empirically: the segment that is already centrally cleared looks much like the segment that is not. We also show that margin practices do not exhibit signs of procyclicality as previously feared, using a new approach to measure haircuts in the repo market at the transaction level.

Our proposed methodology estimates transaction-level haircuts charged between dealer and end-user by matching the individual trade characteristics with identical CUSIP-matched interdealer trades, which we use as a price benchmark. This method avoids estimating haircuts at the end of the day, where the intraday bond repricing contaminates the position-level estimates.

Our findings suggest that the central clearing mandate, with its numerous benefits for market participants, might have limited benefits for haircut pricing. In addition, concerns about procyclical margining may be more an artifact of measurement than a feature of centrally cleared repo markets.

## Notes

The New York Fed's Tri-Party Repo Statistics offer a monthly public snapshot of haircuts by collateral class in the tri-party segment; however, hedge funds generally do not trade in this segment, and thus the tri-party statistics are not informative about the haircuts charged to hedge fund borrowers.

With a longer look-back window we are able to match a higher percentage of sponsored trades. Our headline results do not change meaningfully; however longer windows introduce more measurement error. For instance, expanding to a 60-minute window would lead to a 69% match of all sponsored trades in the data. Also, to check for selection bias we compared the trade characteristics of the matched trades with the unmatched ones, and we find no meaningful difference between the CUSIPs of the two groups.
