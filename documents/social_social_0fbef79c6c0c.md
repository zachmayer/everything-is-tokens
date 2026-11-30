---
url: https://arxiv.org/abs/2611.37691v1
published: 2026-11-27T16:19:25+00:00
source: social
domain: social
license: CC-BY-4.0
---

# Disentangling the Impact of Contracts for Difference on Sequential Electricity Markets: An Iberian Case Study

Two-way Contracts for Difference (CfDs) are now the mandatory design for governmental renewable support schemes in the European Union. They specify payments based on the difference between a strike and a reference price. While they mitigate market risks, production-based CfDs are known to distort short-term markets. We quantify these distortions for CfD designs that vary in strike and reference price in a sequential electricity market. We theoretically derive optimal day-ahead and intraday bidding strategies for CfD-supported wind generators. To disentangle the effects of day-ahead and intraday strategies on aggregate market outcomes, we implement them in a sequential market simulator calibrated to historical bids from the Iberian electricity market. Across all considered CfD designs, we find that wind curtailment is driven primarily by day-ahead market incentives, whereas prices change in up to 45% of hours in both the intraday and day-ahead markets. Although CfDs systematically alter wind offer and bid prices in intraday markets, price changes mainly result from horizontal shifts of intraday supply and demand curves caused by preceding distortions of day-ahead market sales. Compared to a baseline without a production-based CfD, these shifts raise the frequency of negative intraday prices, while increasing intraday prices by up to 93 €/MWh in other hours. Balancing providers are particularly sensitive to these intraday price changes. Changing the reference price period redistributes rather than eliminates operational distortions across sequential markets. Where preserving short-term market signals is a policy objective, the findings support settlement structures that decouple CfD payments from realised generation.

highlights: CfD reference-price design redistributes distortions across sequential markets. Day-ahead incentives drive wind curtailment, partly offset by intraday trading. CfDs alter intraday prices in up to 45% of hours, at least as often as day-ahead prices. Strike and reference prices jointly determine curtailment and price distortions. Production-independent settlement better preserves short-term market signals.

## 1 Introduction

Contracts for Difference (CfDs) are widely used to mitigate price risk for renewable electricity producers. They stipulate payments between contract parties based on the difference between a reference market price and a predetermined strike price. Since 2024, two-way CfDs are the mandatory design for governmental support schemes of renewables in the European Union (EU) (Directive 2024/1711, 2024). Two-way indicates that they allow for payments from and to both contract parties. Therefore, governmental CfDs constitute a hedging instrument for renewable generators as well as the government, which can redistribute CfD payments to consumers. Increasingly, CfDs are also used as private hedging instruments for renewables, particularly power purchase agreements (PPAs) (Beiter et al., 2024; Lezama et al., 2025). Two-way CfDs can be designed in various ways, differing in their settlement unit and reference price (Johanndeiter et al., 2025a). The literature suggests that the design of CfDs not only affects investment choices but also the behaviour of renewables in short-term electricity markets, with important implications for the efficiency of electricity markets. However, quantitative analyses remain largely limited to the effect on the day-ahead (DA) market, with only a few studies examining the impact on subsequent auctions such as intraday (ID) auctions, which we discuss in detail in Section 2.

This work provides a quantitative assessment of the impact of different types of CfDs on short-term electricity markets, taking into account their sequential nature. First, we theoretically derive optimal spot market bidding strategies of renewables that are subject to different types of CfDs (Section 3). They participate in a competitive uniform-price DA auction that is followed by an ID auction. Second, we implement the derived bidding strategies in a simulation framework that matches supply and demand curves in a sequential electricity market (Section 4). We apply our theory and our framework to historically observed bids submitted by wind farms in the Iberian electricity market (MIBEL). Finally, we disentangle the impact of bidding strategies on aggregate DA and ID market outcomes, including electricity prices and wind curtailment (Section 5). By comparing different strike price levels and reference-price periods, the analysis identifies how CfD design choices redistribute operational distortions across sequential markets. These results provide evidence for policymakers when assessing whether CfD settlements should remain linked to realised generation and how alternative reference-price designs affect short-term market efficiency. Section 6 concludes and discusses the resulting policy implications.

## 2 Literature review

Two-way CfDs have two main design elements that determine their impact on investment and operational decisions: the reference price, whose difference from the strike price determines payments between the contract parties, and the unit of payment, namely, electricity generated (in MWh) or capacity installed (in MW). The effect of these design elements on investment decisions, such as the choice of location, rotor size, or hub height of wind farms, materialises in the strike price. This price is typically determined through competitive auctions, in which projects offering the lowest strike prices are awarded CfDs (Anatolitis and Welisch, 2017). The impact of these design elements on operational decisions, in turn, is reflected in the bids submitted to short-term electricity markets.

### 2.1 Investment incentives

Investment incentives of conventional CfDs are determined by the reference price, which is defined as the individual market revenues of renewable generators in (quarter-)hourly trading windows. Consequently, power plants subject to conventional CfDs receive the strike price for each MWh generated or MW of capacity installed, thereby fully hedging price risk (Wagner et al., 2026). The reference price of a production-based conventional CfD is the (quarter-)hourly DA market price, causing the scheme to resemble a feed-in tariff (FIT). In this case, power plants with higher full load hours are more likely to obtain a CfD because they can bid lower strike prices in a competitive auction (Johanndeiter et al., 2025a). Capacity-based support schemes, in turn, have been criticised for giving rise to the ‘steel-in-the-ground’ phenomenon, i.e., incentivising wind turbine designs that maximise installed capacity rather than electricity generation (Boute, 2012; Meus et al., 2021). Both issues can be addressed by more sophisticated CfD designs that decouple individual revenues from CfD payments. Instead of comparing individual revenues with the strike price, these schemes use a reference price based on the revenues of a reference power plant. The output of this reference plant may be determined by a location-specific benchmark (Newbery, 2023), derived from weather data, or based on the average generation profile within a bidding zone (Huntington et al., 2017; Schlecht et al., 2024). Such a design enables power plants that outperform the reference to generate additional revenues, allowing them to submit lower strike prices (Johanndeiter et al., 2025a). For production-based CfDs, lower strike prices can be submitted by power plants with above-average market values, i.e. generation-weighted market revenues, which are associated with lower system costs (Ueckerdt et al., 2013). Conversely, capacity-based CfDs foster investment with capacity-weighted revenues above the reference that do not necessarily coincide with higher market values (Johanndeiter et al., 2025b). Therefore, compared to production-based CfDs, they induce different plant designs and locations. Previous work based on wind investment models (Schmidt et al., 2013; May, 2017; Meus et al., 2021) and historic data for Germany (Grothe and Müsgens, 2013) shows that support scheme design indeed affects location and design of wind farms. However, this incentive only exists when the reference power plant’s revenues differ sufficiently from the investor’s own expected revenues. In turn, this implies higher revenue risks (Johanndeiter et al., 2025b) that can increase investors’ capital costs (Đukan et al., 2025). Furthermore, for CfDs used as private medium-term hedging instruments, Lezama et al. (2025) show how the contract structure and strike price redistribute price risk between contracting parties.

### 2.2 Operational incentives

The fact that production-based conventional CfDs effectively resemble a FIT also shapes their operational incentives: They incentivise maximising output during the operational phase, regardless of market prices. This effect is called “produce-and-forget” incentive and is shown by Andor and Voss (2016) in a theoretical model. De Vos (2015) and Frondel et al. (2022) provide empirical evidence that this operational strategy contributes to the occurrence of negative market prices. Considering operational constraints in a deterministic partial equilibrium model of the Danish electricity market, Rosnes (2014)’ results add that the strategy also leads to inefficient operation of thermal power plants, particularly in terms of the number of costly start-ups, increasing emissions and system costs. The occurrence of negative prices can be reduced by restricting CfD payments to hours with non-negative prices as shown in a partial equilibrium model of a power market including thirteen connected countries (Veenstra and Mulder, 2024). Production-based CfDs with reference prices equal to average market values, in turn, are known to distort operational decisions differently: they add a constant negative or positive premium to market revenues, constituting virtual revenues or costs equal to anticipated CfD payments. Virtual costs cause power plants to withhold dispatch below a price threshold, while virtual revenues induce dispatch even at negative prices. Frondel et al. (2022)’s empirical results demonstrate that a market premium (MP), comparable to this CfD design, reduces the occurrence of negative prices compared to a FIT. However, model-based analyses demonstrate that it also induces negative prices up to the level of the premium, as shown by a stylised economic model of the German electricity market (Pahle et al., 2016), agent-based simulations (Winkler et al., 2016) and Frey et al. (2020), and optimisation models of the European energy system (Veenstra and Mulder, 2024; Johanndeiter et al., 2025a). Therefore, renewable generators are dispatched even when market prices fall below their technical variable costs, particularly down to the negative value of the premium, thereby reducing curtailment. This result is consistent with a unit commitment model of the Spanish market (Chaves-Avila et al., 2017), an optimisation model of the European market (Özdemir et al., 2020) and an empirical analysis of wind offshore power plants in Great Britain (Steenberghe and Ovaere, 2026). Virtual costs also affect the ID market and balancing payments; when the reference price exceeds the strike price, generators must pay the difference to the counterparty for every MWh generated. As a result, they can increase profits by curtailing output and purchasing DA committed volumes in the ID market, or by settling them at the imbalance price if the respective prices fall below the payment obligation (Schlecht et al., 2024; Khodadadi and Poudineh, 2024). Based on historical electricity price data from the German DA and ID market, Stecher et al. (2025) quantify the number of hours where such incentives are prevalent, finding them most relevant in high-price years such as 2022, affecting 23% of hours. However, historical evidence from Germany, France, and Belgium indicates that negative ID prices were correlated with forecast errors and imbalance settlement prices, suggesting no historical relationship with support scheme design (De Vos, 2015). More recent evidence based on panel data from offshore wind farms in Great Britain indicates that generators are less likely to curtail output when CfD payments exceed the imbalance price, and more likely to do so when the opposite applies (Steenberghe and Ovaere, 2026). Due to these operational distortions induced by production-based CfDs, several scholars argue for the introduction of production-independent CfDs (Huntington et al., 2017; Newbery, 2023; Schlecht et al., 2024). Table 1 summarises previous work on the effect of renewable support schemes on operational decisions and market prices.

Table 1: Overview of previous literature on operational effects induced by renewable support schemes

| Paper | Method | Result |
|----|----|----|
| Rosnes (2014) | Deterministic partial equilibrium model of Danish electricity market | Operational inefficiencies highest under FIT, lower for MP, lowest for capacity-based support scheme |
| De Vos (2015) | Empirical analysis of historic German, French and Belgian electricity market results | More negative prices in Germany due to FIT |
| Andor and Voss (2016) | Theoretical model | Dispatch at any price under FIT |
| Pahle et al. (2016) | Stylised economic model of German electricity market | Negative prices caused by MP; lower curtailment |
| Winkler et al. (2016) | Agent-based simulation of the German electricity market | Negative prices caused by MP |
| Frey et al. (2020) | Agent-based simulation of the German electricity market | Negative prices caused by MP |
| Özdemir et al. (2020) | Optimisation model of the European energy system, support schemes implemented via constraints | Production-based support reduces curtailment compared to capacity-based support |
| Frondel et al. (2022) | Nonparametric modeling using historic German data | Reduction of negative prices for MP compared to FIT |
| Schlecht et al. (2024) | Conceptual discussion | Production-based CfDs distort DA and ID market bids |
| Khodadadi and Poudineh (2024) | Conceptual discussion | Production-based CfDs distort DA and ID market bids |
| Veenstra and Mulder (2024) | Partial equilibrium model of European power market | CfDs that restrict payments to hours with non-negative prices reduce occurrence of negative prices |
| Johanndeiter et al. (2025a) | Optimisation model of the European energy system, support schemes implemented by altering cost parameters | Production-based CfDs distort market prices and curtailment |
| Steenberghe and Ovaere (2026) | Panel data analysis of offshore wind farms subject to different support schemes in Great Britain | Production-based CfDs decrease DA curtailment and distort response to imbalance prices |

### 2.3 Research gap

Overall, a production-independent CfD design with difference payments based on revenues of a reference power plant appears favourable from an operational perspective, but its induced investment incentives remain ambiguous. While effects of investment incentives have been investigated widely, a detailed quantitative assessment of operational distortions is needed to fully evaluate this trade-off. Due to the recent introduction of two-way CfDs as a mandatory supports scheme in the European Union (Directive 2024/1711, 2024), several member states are reforming their national support schemes. These reforms require policy choices regarding whether CfD settlements should depend on realised generation, how reference prices should be defined, and how strike-price levels interact with short-term market incentives. Previous quantitative studies on operational effects remain largely limited to the DA market, while impacts on ID markets and balancing behaviour have been addressed mainly conceptually and quantified only to a limited extent. This study addresses this gap by quantifying how alternative CfD designs redistribute distortions across sequential DA and ID markets, providing evidence to support these policy-design choices. To the best of our knowledge, this study is the first to theoretically derive CfD-dependent bidding strategies in a sequential electricity market and to quantitatively disentangle their impact on aggregate market outcomes.

## 3 Theoretical Background

We consider a renewable power plant participating in an electricity market that consists of two sequential uniform-price-auctions for electricity taking place one day before delivery (i.e., DA market) and a time closer to delivery (i.e., ID market). We assume the renewable power plants to be subject to private or governmental two-way CfDs that stipulate payments between the contract parties based on an ex ante defined strike price and an ex post reference market price. The definition of the reference market price differs by CfD types that are additionally distinguished by the unit of payment (volume of electricity generated or capacity installed). In the following, we derive optimal bidding strategies for renewable power plants in the DA and ID auctions, depending on the specific design of the CfD. Particularly, we consider renewable power plants’ expected short-term profit functions at the time of each auction, when market clearing prices and available capacity are unknown, and investment costs are sunk.

### 3.1 Market setup

A power plant in our market setup has the following ex post short-term profit function in a given hour $t$:

$$\Pi_{t}^{\text{type}}=q_{t}^{DA}\cdot p_{t}^{DA}+q_{t}^{ID}\cdot p_{t}^{ID}-Q_{t}\cdot c+(Q_{t}-q_{t}^{DA}-q_{t}^{ID})\cdot p_{t}^{imb}+P^{\text{type}},$$

where, $q^{DA}_{t}$ represents the quantity sold day ahead and $q^{ID}_{t}$ the quantity sold (bought) ID if positive (negative). Variable $Q_{t}$ is defined as total actual generation. The variables $p^{DA}_{t}$ and $p^{ID}_{t}$ denote the clearing prices of the DA and ID auction, respectively, while $c$ describes constant marginal costs of electricity generation. Differences between actual generation, $Q_{t}$, and scheduled generation, $q^{DA}_{t}+q^{ID}_{t}$, are penalised with the imbalance price $p_{t}^{imb}$, whose sign depends on the system balance. If system load is higher than system generation (i.e. the grid frequency is lower than 50 Hz), $p_{t}^{imb}$ is positive and negative otherwise. We assume that the power plant’s imbalance is aligned with the overall system imbalance, such that $(Q_{t}-q_{t}^{DA}-q_{t}^{ID})\cdot p_{t}^{imb}\leq 0$. Therefore, power plants would curtail output if available capacity is higher than total wholesale market sales in order to avoid paying the balancing price for the excess generation. Furthermore, we assume total sales not to exceed available generation, $q_{t}^{DA}+q_{t}^{ID}\leq Q_{t}$, and that generators are not allowed to purchase electricity ID if their net generation reaches zero, $q_{t}^{DA}+q_{t}^{ID}\geq 0$. Hence, all renewable power plants that successfully settle are net sellers over all market sequences. Overall, these assumptions imply that $q_{t}^{DA}+q_{t}^{ID}\in[0,\,Q_{t}]$. Finally, power plants can be subject to CfD payments, $P^{\text{type}}$, defined by the difference of strike price $S$ and a possibly time-dependent reference price $p_{t}^{R,\text{type}}$ that differ by CfD type $\in[\text{none},\text{cap},\text{hourly},\text{constant}]$. Besides a case with no CfD ($P^{\text{none}}=0$), we consider the following CfD types, whose specific payment functions $P^{\text{type}}$ are presented in Section 3.2:

- 1. cap: the reference price $p^{\text{R,cap}}_{t}=\bar{r}$ is constant throughout the entire contract duration $T$, and its difference to the strike price is paid by capacity $\bar{Q}$,

- 2. hourly: the reference price is defined as the hourly DA market price $p_{t}^{R,\text{hourly}}=p_{t}^{DA}\,\forall\,t\in T$ and its differences to the strike price are paid by total production $Q_{t}$,

- 3. constant: the reference price is defined as a constant value $p_{t}^{R,\text{constant}}=v_{\tau}\,\forall\,t\in\tau$ over a certain period $\tau$ and its differences to the strike price are paid by total production $Q_{t}$.

In this market setup, power plants submit supply schedules to auctions $s\in\{\text{DA},\text{ID}\}$ and, in the ID market, may also submit demand schedules to buy electricity. Each schedule consists of up to $N$ steps indexed by $n$, with pairs $(q_{n},p_{n})$, where $q_{n}$ is the quantity offered or bid at price $p_{n}$. For a uniform market clearing price $p_{t}^{s}$, supply steps clear when their offer price is below the clearing price, while ID demand steps clear when their bid price is greater than or equal to the ID clearing price:

$$S_{t}^{s}(p_{t}^{s};p_{n})$$ $$=\begin{cases}q_{n},&\text{if }p_{n}<p_{t}^{s},\\
0,&\text{otherwise},\end{cases}$$ $$D_{t}^{ID}(p_{t}^{ID};p_{n})$$ $$=\begin{cases}-q_{n},&\text{if }p_{n}\geq p_{t}^{ID},\\
0,&\text{otherwise}.\end{cases}$$

Hence, $q_{t}^{s}=\sum_{n=1}^{N}S_{t}^{s}(p_{t}^{s};p_{n})$ and the net ID position is $q_{t}^{ID}=\sum_{n=1}^{N}S_{t}^{ID}(p_{t}^{ID};p_{n})+\sum_{n=1}^{N}D_{t}^{ID}(p_{t}^{ID};p_{n})$, where purchases enter with a negative sign. In the following, we use $(q_{n},p_{n})^{S,DA}$ for the $n$th DA offer, $(q_{n},p_{n})^{S,ID}$ for the $n$th ID offer, and $(q_{n},p_{n})^{D,ID}$ for the $n$th ID bid.

### 3.2 Bidding strategies

We derive optimal bidding strategies of renewable power plants in the described market setting and that are subject to (i) no production-based CfD, (ii) the production-based hourly CfD and (iii) the production-based constant CfD.

Throughout the derivation, subscript $t$ denotes the delivery hour and $n$ the step of an offer or bid schedule. Superscripts DA and ID denote the market sequence, while $S$ and $D$ distinguish supply offers from demand bids. Variables with a hat denote expectations formed at the time of the auction, before market clearing and before final available generation is known. Variables without a hat denote realised or already-cleared values. Thus, $\hat{p}_{t}^{s}$ and $\hat{q}_{t}^{s}$ are expected clearing prices and quantities, while $p_{t}^{s}$ and $q_{t}^{s}$ denote their realised counterparts.

#### 3.2.1 No production-based CfD

Without a production-based CfD, the DA bidding strategy follows directly from expected short-term profits,

$$\hat{\Pi}^{DA,\text{none}}_{t}=\hat{q}_{t}^{DA}\cdot(\hat{p}_{t}^{DA}-c).$$

Profits increase with sold quantity whenever the DA clearing price exceeds marginal generation costs. The optimal DA offer is therefore to submit the available forecasted generation at marginal cost, $(q_{1},p_{1})^{S,DA}=(\hat{Q}_{t}^{DA},c)$.

After the DA auction, the plant updates its available generation forecast to $\hat{Q}_{t}^{ID}$ and submits ID offers or bids according to

$$\hat{\Pi}_{t}^{ID,\text{none}}=\hat{q}_{t}^{ID}\cdot\hat{p}_{t}^{ID}+q_{t}^{DA}\cdot p_{t}^{DA}-(q_{t}^{DA}+\hat{q}_{t}^{ID})\cdot c+\min\{0,(\hat{Q}_{t}^{ID}-q_{t}^{DA}-\hat{q}_{t}^{ID})\cdot\hat{p}_{t}^{imb}\}.$$

If $\hat{Q}_{t}^{ID}\geq q_{t}^{DA}$, additional ID sales affect generation but not imbalance payments. The plant therefore offers its remaining available generation at marginal cost, $(q_{1},p_{1})^{S,ID}=(\hat{Q}_{t}^{ID}-q_{t}^{DA},c)$, and may buy back its DA commitment whenever the ID price is below marginal generation costs, $(q_{1},p_{1})^{D,ID}=(-q_{t}^{DA},c)$. If $\hat{Q}_{t}^{ID}<q_{t}^{DA}$, the plant first bids for the missing generation at the expected imbalance price, $(q_{1},p_{1})^{D,ID}=(\hat{Q}_{t}^{ID}-q_{t}^{DA},\hat{p}_{t}^{imb})$, and may additionally buy back the remaining DA commitment if the ID price is below marginal generation costs, $(q_{2},p_{2})^{D,ID}=(-\hat{Q}_{t}^{ID},c)$. The detailed case derivations are provided in A.2.

Overall, without a production-based CfD, quantity bids are driven by expected generation, while price bids reflect marginal generation costs and avoided imbalance payments. These bids can therefore be considered efficient in the absence of CfD-induced virtual costs or revenues (cf. Section 2).

##### Capacity-based CfD

It is straightforward to show that the same bidding strategies hold for any CfD, where payments are not defined based on actual generation. For the capacity-based CfD defined in Section 3.1, ex post profits are given by

$$\Pi^{\text{cap}}_{t}=q_{t}^{DA}\cdot p_{t}^{DA}+q_{t}^{ID}\cdot p_{t}^{ID}-Q_{t}\cdot c+(Q_{t}-q_{t}^{DA}-q_{t}^{ID})\cdot p_{t}^{imb}+\bar{Q}\cdot(S-\bar{r}).$$

For all derivations above, the term $\bar{Q}\cdot(S-\bar{r})$ that describes the CfD payments based on installed capacity $\bar{Q}$, would be eliminated, as DA and ID sales/purchases only affect generation and not the installed capacity. Hence, bids in both auctions are the same as in the absence of any CfD (cf. also Khodadadi and Poudineh (2024)).

#### 3.2.2 Production-based CfD with hourly reference price

Now, we consider the production-based hourly CfD, with the reference price defined as the DA market price in time step $t$, $p^{R,\text{hourly}}=p_{t}^{DA}$, and payments made by volume produced. For this CfD, the ex post profit function is given by

$$\Pi^{\text{hourly}}_{t}=q_{t}^{DA}\cdot p_{t}^{DA}+q_{t}^{ID}\cdot p_{t}^{ID}-Q_{t}\cdot c+(Q_{t}-q_{t}^{DA}-q_{t}^{ID})\cdot p_{t}^{imb}+Q_{t}\cdot(S-p_{t}^{DA}).$$

For a power plant subject to the hourly CfD, profits from selling offer $(q_{n},p_{n})^{S,DA}$ DA are at least zero, if $\hat{\Pi}^{DA,\text{hourly}}_{t}=q_{n}\cdot p_{n}+q_{n}\cdot(S-p_{n})-q_{n}\cdot c=q_{n}\cdot(S-c)\geq 0\Leftrightarrow S\geq c$. The inequality shows that profits are increasing for any $q_{n}$, if the strike price is higher than the marginal costs of electricity generation. Effectively, the DA price is irrelevant for the power plant as it receives $(S-c)$ for each kWh sold DA. Hence, under the derived condition, power plants sell available power generation $\hat{Q}^{DA}_{t}$ for any price up to the minimum price, $p^{DA}_{min}$, such that the 1^(st) and only offer is $(q_{1},p_{1})^{S,DA}=(\hat{Q}^{DA}_{t},p^{DA}_{min})$ if $\ S\geq c$.

The bid implies that renewables subject to an hourly CfD sell power, even if the market price does not cover the marginal cost of electricity generation. This result is in line with previous literature on the CfD-induced distortion of the DA market, known as the ‘produce-and-forget’ effect (cf. Section 2).

After the DA auction is cleared, expected ID profits under the hourly CfD become:

$$\hat{\Pi}_{t}^{ID,\text{hourly}}=\hat{q}_{t}^{ID}\cdot\hat{p}_{t}^{ID}+q_{t}^{DA}\cdot p_{t}^{DA}-(q_{t}^{DA}+\hat{q}_{t}^{ID})\cdot(c-S+p_{t}^{DA})+$$ $$\min\{0,\,(\hat{Q}_{t}^{ID}-q_{t}^{DA}-\hat{q}_{t}^{ID})\cdot\hat{p}_{t}^{imb}\}.$$

Compared to the case without a production-based CfD, marginal generation costs are replaced by the virtual marginal cost $c-S+p_{t}^{DA}$ (c.f Section 2). Therefore, if $\hat{Q}_{t}^{ID}\geq q_{t}^{DA}$, the optimal ID offer is $(q_{1},p_{1})^{S,ID}=(\hat{Q}_{t}^{ID}-q_{t}^{DA},c-S+p_{t}^{DA})$, while the corresponding buy-back bid is $(q_{1},p_{1})^{D,ID}=(-q_{t}^{DA},c-S+p_{t}^{DA})$. If $\hat{Q}_{t}^{ID}<q_{t}^{DA}$, the first demand bid for missing generation remains unchanged, $(q_{1},p_{1})^{D,ID}=(\hat{Q}_{t}^{ID}-q_{t}^{DA},\hat{p}_{t}^{imb})$, because CfD payments do not affect imbalance payments. The additional buy-back bid is then $(q_{2},p_{2})^{D,ID}=(-\hat{Q}_{t}^{ID},c-S+p_{t}^{DA})$. The detailed price-threshold derivations are provided in A.2.

Thus, hourly CfD payments enter ID offers and buy-back bids as virtual marginal costs or revenues whenever the corresponding quantity affects physical generation. If $p_{t}^{DA}>S$, the plant must pay the CfD counterparty for each MWh generated, increasing its incentive to buy back DA commitments and curtail output. If $p_{t}^{DA}<S$, positive CfD payments reduce this incentive and may require negative ID prices for buy-back to become profitable.

#### 3.2.3 Production-based CfD with constant reference price

Finally, we consider a CfD with a reference price that is constant over a certain period of time, $\tau$, $p^{R,\text{constant}}=v_{\tau}\,\forall\,t\in\tau$. For a power plant subject to this type of CfD, which we deem constant CfD, ex post profits become:

$$\Pi_{t}^{\text{constant}}=q_{t}^{DA}\cdot p_{t}^{DA}+q_{t}^{ID}\cdot p_{t}^{ID}+(Q_{t}-q_{t}^{DA}-q_{t}^{ID})\cdot p_{t}^{imb}+Q_{t}\cdot(S-v_{\tau}-c)$$

Hence, in the DA market, bid $(q_{1},p_{1})^{S,DA}$ with $q_{1}=\hat{Q}_{t}^{DA}$ is more or equally profitable than selling nothing DA, if $\Pi^{DA,\text{constant}}_{t}=\hat{q}_{t}^{DA}\cdot\hat{p}_{t}^{DA}+\hat{q}_{t}^{DA}\cdot(S-\hat{v}_{\tau}-c)\geq 0\Leftrightarrow\hat{p}_{t}^{DA}\geq(c-S+\hat{v}_{\tau})$. This implies that the power plants offer available power $q_{1}=\hat{Q}_{t}^{DA}$ for a price that is equal to its marginal cost of electricity generation plus anticipated payments that – depending on expectations on the reference price, $\hat{v}_{\tau}$, and the strike price $S$ – can be positive or negative $p_{1}=c+\hat{v}_{\tau}-S$, i.e. $(q_{1},p_{1})^{S,DA}=(\hat{Q}_{t}^{DA},c+\hat{v}_{\tau}-S)^{S,DA}$.

In contrast to the hourly CfD, the constant production-based CfD does not incentivise generating electricity at any price. However, depending on the relationship between the strike price and the reference price, it can lead to power plants dispatching at prices below or above technical marginal costs of electricity generation, causing inefficient dispatch.

After the DA auction is cleared, the expected ID profits under the constant production-and-forget incentive CfD become:

$$\hat{\Pi}_{t}^{ID,\text{constant}}=\hat{q}_{t}^{ID}\cdot\hat{p}_{t}^{ID}+q_{t}^{DA}\cdot p_{t}^{DA}-(q_{t}^{DA}+\hat{q}_{t}^{ID})\cdot(c\ -S+\hat{v}_{\tau})$$ $$+\min\{0,\,(\hat{Q}_{t}^{ID}-q_{t}^{DA}-\hat{q}_{t}^{ID})\cdot\hat{p}_{t}^{imb}\}$$

It becomes evident that profits are equivalent to the hourly CfD case after replacing $p_{t}^{DA}$ in Equation (7) by $\hat{v}_{\tau}$. Therefore, the bidding logic is also equivalent: for $\hat{Q}_{t}^{ID}\geq q_{t}^{DA}$, the optimal ID offer is $(q_{1},p_{1})^{S,ID}=(\hat{Q}_{t}^{ID}-q_{t}^{DA},c-S+\hat{v}_{\tau})$; for $\hat{Q}_{t}^{ID}<q_{t}^{DA}$, the missing-generation bid is $(q_{1},p_{1})^{D,ID}=(\hat{Q}_{t}^{ID}-q_{t}^{DA},\hat{p}_{t}^{imb})$; and in both cases the buy-back bid is $(q_{2},p_{2})^{D,ID}=(\max\{-q_{t}^{DA},-\hat{Q}_{t}^{ID}\},c-S+\hat{v}_{\tau})$.

Analogously to the hourly production-based CfD, the constant CfD induces virtual marginal costs at the level of anticipated CfD payments that distort ID price bids when the corresponding quantity bid affects electricity generation. While strategies are equivalent, it is important to note that under the constant production-based CfD, price bids are constant over the reference period used to calculate $v_{\tau}$. In contrast, under the hourly CfD, they vary from hour to hour with the DA market price, since the reference price equals the market price by definition, limiting the average deviation between the two. Effects on price bids and resulting curtailment under the constant CfD are therefore expected to be more pronounced.

### 3.3 Summary

Table 2 sums up the identified bidding strategies. Overall, renewable power plants submit offer and bid schedules for four different reasons: (i) to offer their available capacity DA; (ii) to offer their remaining generation ID if the ID forecast, $\hat{Q}_{t}^{ID}$, exceeds DA sales, $q_{t}^{DA}$; (iii) to buy missing generation, if capacity forecasts decline below DA commitments ($\hat{Q}_{t}^{ID}<q_{t}^{DA}$) and (iv) to buy back DA commitments ID to save production costs and if relevant, CfD payments. While the strategy to buy missing generation is not affected by production-based CfDs, price bids in all other situations reflect virtual marginal costs arising from CfD payments. An exception is the DA market price bid under the hourly CfD. In this case, the reference price cancels out of the profit function, such that the power plant bids at the auction’s minimum price regardless of market conditions. Overall, the offer bid distortions of production-based CfD affect the DA market supply curve with potential consequences for wind generation and equilibrium prices. In the ID market, both supply and demand curves are affected by offer and bid price distortions. In the following section, we develop a simulation model to study the effect of the derived distortions on aggregate market outcomes based on a case study for the Iberian electricity market.

Table 2: Summary of bidding strategies

|  | Quantity bid | Price bid |  |  |
|----|----|----|----|----|
|  | All | No CfD | Hourly CfD | Constant CfD |
| Day-ahead offer: available generation | $\hat{Q}_{t}^{DA}$ | $c$ | $p^{DA}_{min}$ | $c-S+\hat{v}_{\tau}$ |
| Intraday offer if $\hat{Q}_{t}^{ID}\geq q_{t}^{DA}$: remaining generation | $\hat{Q}_{t}^{ID}-q_{t}^{DA}$ | c | $c-S+p_{t}^{DA}$ | $c-S+\hat{v}_{\tau}$ |
| Intraday bid if $\hat{Q}_{t}^{ID}<q_{t}^{DA}$: missing generation | $\hat{Q}_{t}^{ID}-q_{t}^{DA}$ | $\hat{p}_{t}^{imb}$ | $\hat{p}_{t}^{imb}$ | $\hat{p}_{t}^{imb}$ |
| Intraday bid: buy-back strategy | $\max\{-q_{t}^{DA},-\hat{Q}_{t}^{ID}\}$ | $c$ | $c-S+p_{t}^{DA}$ | $c-S+\hat{v}_{\tau}$ |

## 4 Methodology

We quantify the market distortions induced by production-based CfDs using an agent-based sequential market simulator calibrated to historical MIBEL bids for 2025. The simulator reconstructs a DA auction followed by an ID auction, allowing us to disentangle how CfD-induced bidding strategies affect each market sequence.

### 4.1 Sequential Market Simulator and Data

The simulator models the MIBEL market, covering the Spanish and Portuguese bidding zones. It is implemented in Python and reconstructs hourly uniform-price DA and ID auctions. The market-clearing engine uses Gurobi to determine the clearing price $p_{t}^{s}$ and accepted volumes $q_{t}^{s}$ for auction $s\in\{\text{DA},\text{ID}\}$ by maximising total social welfare from aggregate cumulative supply and demand step functions.

The simulation is initialised with historical price-quantity bids submitted to MIBEL and published by its nominated electricity market operator (OMIE, 2026). Since the raw data include unit identifiers, bid directions, and price-quantity pairs but no explicit technology labels, we classify market units into mutually exclusive technology categories by sequentially querying official databases from Iberian market operators. The detailed classification algorithm is reported in B. We validate the classification by comparing historical wind bids with actual wind generation from the ENTSO-E Transparency Platform (European Network of Transmission System Operators for Electricity (ENTSO-E), 2026); total wind DA offers amount to 94% of observed wind generation in 2025.

### 4.2 Scenario Implementation and Parameterisation

Historical submitted hourly quantities are used as the initial DA capacity forecast of strategic wind onshore units, $\hat{Q}_{t}^{DA}$. These units submit DA offers according to the bidding strategies derived in Section 3. After DA clearing, they receive an updated ID capacity forecast, $\hat{Q}_{t}^{ID}$, and submit ID offer and demand schedules. Forecast updates are modelled using a uniform stochastic deviation of up to $\pm 5\%$ from the cleared DA position (IEA Wind TCP Task 25, 2021). All non-strategic units retain their historical OMIE bids.

We simulate eleven runs. Scenario 0 reconstructs the historical OMIE order books without bid manipulation and is used for model validation. Scenario 1 is the baseline without a production-based CfD, where strategic wind units bid at marginal cost, set to $c=0$. Scenarios 2–4 represent hourly production-based CfDs with strike prices of 20, 45, and 70 €/MWh. Scenarios 5–7 use monthly wind market values $v_{m}$ as constant reference prices, and Scenarios 8–10 use the annual wind market value $v_{y}$, again for the same three strike prices. By applying all strategic bidding rules to the same underlying OMIE order book, differences across scenarios can be attributed to the CfD-induced bidding distortions. The full experimental setup is summarised in Table 3.

Table 3: Experimental setup and parameterisation

| Parameter | Symbol | Description |
|----|----|----|
| Simulation horizon | – | Jan. 1–Dec. 31, 2025 (OMIE 2025 dataset, 8,760 hours) |
| Wind strike prices | $S$ | Low: 20, base: 45, high: 70 €/MWh |
| Monthly reference price | $v_{m}$ | Monthly wind generation-weighted average DA price (81.18, 102.23, 49.25, 23.42, 21.83, 72.62, 66.42, 68.41, 59.12, 63.21, 52.11 and 71.96 €/MWh) |
| Annual reference price | $v_{y}$ | Wind generation-weighted average DA price over the full simulation horizon (60.67 €/MWh) |
| DA-ID wind forecast deviation | $\epsilon$ | $\pm 5\%$ (uniform stochastic distribution) |
| Expected imbalance penalty | $p_{t}^{imb}\,\forall\,t\in T$ | 500 €/MWh (risk-averse threshold enforcing sequential hedging) |
| DA minimum price | $p_{min}^{DA}$ | $-500$ €/MWh (minimum price in MIBEL DA market (OMIE, 2026)) |

The base strike price is set to 45 €/MWh, reflecting a representative levelised cost of electricity (LCOE) (DESNZ and Limited, 2025). The low and high strike prices, 20 and 70 €/MWh, capture sensitivity to technology costs and CfD auction competitiveness. The low value reflects highly competitive recent auctions in Spain and Portugal (Schneider Electric, 2021; International Energy Agency, 2020), while the high value represents undersubscribed German wind auctions in 2023 (Bundesnetzagentur, 2023).

In the constant production-based CfD scenarios, the reference price is a technology-specific market value rather than the hourly clearing price. We calculate $v_{\tau}$ as the ex-post generation-weighted average DA market price of the strategic wind portfolio in the baseline scenario:

$$v_{\tau}=\frac{\sum_{t\in\tau}\sum_{u\in U}q_{t,u}^{DA}p_{t}^{DA}}{\sum_{t\in\tau}\sum_{u\in U}q_{t,u}^{DA}},$$

where $U$ is the set of strategic wind units, $q_{t,u}^{DA}$ is the cleared DA volume of unit $u$ in hour $t$, and $p_{t}^{DA}$ is the DA market clearing price. We compute this value over each month, $v_{m}$, and over the full simulation year, $v_{y}$. This follows the logic of European market-value-based support schemes, such as the German Marktwert design (EEG, 2014). The use of baseline values implies that wind generators form expectations based on an undistorted market; limitations of this assumption are discussed below.

An elevated imbalance penalty of 500 €/MWh is implemented within the optimisation constraints. Rather than attempting to forecast average realised imbalance costs, this penalty is treated as a behavioural constraint, i.e., an algorithmic “Big M” parameter. It prevents the model from substituting physical correction with inexpensive settlement of deviations. Because the objective of the simulation is to isolate cross-market DA-to-ID arbitrage incentives, this conservative threshold enforces risk-averse sequential hedging and confines strategic volume to the simulated ID order book rather than to unmodelled balancing markets.

### 4.3 Ex-Post Evaluation Metrics and Settlement

As a validation step, we compare the baseline case (Scenario 1) with the historical market reconstruction (Scenario 0). Table 6 in C shows that Scenario 1 reproduces Scenario 0 reasonably well, with comparable average DA and ID prices and traded volumes, thereby supporting the validity of the sequential market framework. Small deviations, particularly in curtailment, are expected because observed renewable bids are affected by existing Spanish and Portuguese support schemes, while the baseline scenario applies bids derived under the assumption of purely market-based revenues.

Following the simulated auction sequence, an ex-post realisation phase is conducted to compute three core distortion metrics: price deviation, wind curtailment, and agent profitability. For price deviation, we analyse mean DA and ID prices ($\bar{p}^{DA}_{p}$ and $\bar{p}^{ID}_{p}$) and their standard deviations ($\sigma^{DA}_{p}$ and $\sigma^{ID}_{p}$) as indicators of price volatility. To isolate market distortions induced by CfD arbitrage from exogenous weather forecast errors, we assume that the ID generation forecast is perfectly accurate at delivery, such that actual physical capacity $Q_{t}$ equals the ID forecast $\hat{Q}_{t}^{ID}$.

The final net market position of the agent is given by the sum of its cleared DA and ID volumes, with $q_{t}^{ID}$ taking a negative value when the agent buys back energy:

$$q_{t}^{net}=q_{t}^{DA}+q_{t}^{ID}.$$

Comparing available capacity $Q_{t}$ with the net market position yields physically delivered energy ($q_{t}^{del}$), market-based curtailment ($q_{t}^{curt}$), and any remaining imbalance shortfall ($q_{t}^{short}$):

$$q_{t}^{del}$$ $$=\min\{Q_{t},q_{t}^{net}\},$$ $$q_{t}^{curt}$$ $$=\max\{0,\,Q_{t}-q_{t}^{net}\},$$ $$q_{t}^{short}$$ $$=\min\{0,\,Q_{t}-q_{t}^{net}\}.$$

Because we assume perfect ID weather forecasting, any shortfall in the realisation phase is strictly the result of an agent’s inability to clear its ID bids.

To disentangle curtailment resulting from the DA and ID markets, we apply a sequential marginal decomposition. First, we calculate the pre-ID curtailment, defined as available energy not cleared in the DA auction:

$$q_{t}^{curt,DA}=\max\{0,\,Q_{t}-q_{t}^{DA}\}.$$

The marginal ID impact is then defined as the difference between final total curtailment and this DA baseline:

$$q_{t}^{curt,ID}=q_{t}^{curt}-q_{t}^{curt,DA}.$$

This definition yields a positive value when agents buy back previously cleared volumes and increase curtailment, and a negative value when the ID market integrates surplus energy and decreases curtailment.

For the final financial settlement, residual shortfalls are valued using a simplified imbalance-price proxy. This choice is motivated by ERSE-reported system service indicators, according to which imbalance-related charges represented approximately 5% of the spot price in 2025 up to August (Apolinário, 2025). We therefore set $p_{t}^{imb}=1.05\,p_{t}^{DA}$ for the ex-post valuation of uncleared shortfalls. This proxy should not be interpreted as a detailed representation of the imbalance settlement mechanism, which depends on balancing energy activation, imbalance direction, and settlement-period conditions (European Commission, 2017). By isolating physical market revenues from CfD settlement payments, we calculate the ex-post net profit for each scenario.

The baseline net profit without a production-based CfD is calculated as

$$\Pi_{t}=q_{t}^{DA}p_{t}^{DA}+q_{t}^{ID}p_{t}^{ID}+q_{t}^{short}p_{t}^{imb}-q_{t}^{del}c.$$

The net profit for wind farms subject to a production-based hourly CfD incorporates the hourly reference settlement:

$$\Pi_{t}^{hourly}=q_{t}^{DA}p_{t}^{DA}+q_{t}^{ID}p_{t}^{ID}+q_{t}^{short}p_{t}^{imb}-q_{t}^{del}c+q_{t}^{del}(S-p_{t}^{DA}).$$

The constant CfD net profit relies on the constant reference market value $v_{\tau}$, where $\tau$ represents either a month or the full simulation horizon:

$$\Pi_{t}^{constant}=q_{t}^{DA}p_{t}^{DA}+q_{t}^{ID}p_{t}^{ID}+q_{t}^{short}p_{t}^{imb}-q_{t}^{del}c+q_{t}^{del}(S-v_{\tau}).$$

By tracking shifts in average DA and ID clearing prices, aggregate market-based curtailment, and profit components across all simulation runs, we quantify and disentangle the structural impact of each CfD design by market sequence.

## 5 Results

This section quantifies how production-based CfD designs affect DA and ID market outcomes in the Iberian electricity market. We first illustrate the main distortion mechanisms using selected hourly auctions and average wind bids. We then analyse aggregate effects on prices, wind curtailment, traded volumes, and generator profits, before discussing implications and limitations.

### 5.1 Mechanisms of Distortion: Hourly Auctions and Average Bids

This subsection illustrates the main distortion mechanisms using four simulated hourly DA and ID auctions with large ID price deviations from the baseline, identified in Table 5 in C. We then analyse average wind offer and bid prices and quantities to assess which mechanisms dominate across the full simulation horizon.

##### Hourly distortion mechanisms

Figures 1–4 show that production-based CfDs affect ID market outcomes through both vertical and horizontal shifts of wind offer and bid curves. Vertical shifts arise because anticipated CfD payments enter wind generators’ ID offers and buy-back bids as virtual marginal costs or revenues. This effect is most visible in Figure 1, where a high DA reference price and a low strike price under the hourly CfD make buy-back bids price-setting in the ID market. In this case, wind generators have an incentive to curtail physical generation and repurchase their DA commitments whenever the ID price remains below marginal generation costs plus the expected CfD payment.

Horizontal shifts originate from preceding DA distortions. Figure 2 shows that lower DA offer prices under the hourly CfD increase DA wind sales, which increases ID demand for missing generation and buy-back volumes. Conversely, Figure 3 shows that higher DA offer prices under the monthly CfD reduce DA wind sales and leave more generation available for ID offers, shifting the ID supply curve to the right. Figure 4 illustrates the opposite case: virtual marginal revenues under the annual CfD increase DA wind sales, reduce remaining ID supply, and create upward pressure on the ID price. Overall, these examples show that ID price distortions are not only caused by altered ID bid prices, but also by DA-induced changes in the quantities submitted to the ID market.

Figure 1: DA and ID supply and demand curves during period 7,218 in the Baseline scenario and the hourly CfD with a strike price of 20 €/MWh.

Figure 2: DA and ID supply and demand curves during period 3,327 in the Baseline scenario and the hourly CfD with a strike price of 45 €/MWh.

Figure 3: DA and ID supply and demand curves during period 693 in the Baseline scenario and the monthly CfD with a strike price of 20 €/MWh.

Figure 4: DA and ID supply and demand curves during period 4,785 in the Baseline scenario and the annual CfD with a strike price of 70 €/MWh.

##### Average bids

Figures 5 and 6 assess the prevalence of these mechanisms across all scenarios. Figure 5 shows that expected CfD payments increase average wind offer and bid prices for strike prices of 20 and 45 €/MWh, while expected payments to wind generators lower them for a strike price of 70 €/MWh. This pattern applies to DA, ID offer, and ID bid prices under monthly and annual CfDs. Under the hourly CfD, DA offers are always submitted at the minimum price of $-500$ €/MWh by construction.

Figure 5: Mean absolute DA and ID offer and bid prices applied in the Baseline (Basel.) scenario and their difference ($\Delta$) to those applied under scenarios with production-based CfD.

Figure 6 shows that DA outcomes determine the quantity shifts observed in the ID market. When CfDs increase DA wind sales, less capacity remains available for ID offers, while ID demand for missing generation and buy-back increases. When CfDs reduce DA wind sales, the opposite occurs: more wind generation remains available for ID offers and ID demand decreases. Across all scenarios, average cleared ID wind offers slightly exceed cleared ID wind bids, indicating that ID wind sales exceed wind purchases on average. Thus, the dominant mechanisms are increased remaining wind generation and increased demand for missing generation, rather than aggregate buy-back-driven curtailment.

Figure 6: Mean submitted and cleared wind energy offers and bids in the DA and ID markets across the Baseline (Basel.) and nine CfD scenarios.

### 5.2 Aggregate Market Outcomes

This subsection analyses how distortions in price and quantity bids affect aggregate market outcomes, disentangling effects resulting from the DA and ID markets.

##### Market clearing prices

Figure 7 compares DA and ID price duration curves across CfD scenarios, while Table 4 shows the share of hours in which prices are equal to, lower than, or higher than the baseline. Across all CfD designs, ID prices are affected at least as frequently as DA prices, changing in up to 45% of hours. However, ID price changes occur in both directions and therefore have a smaller effect on annual mean prices. By contrast, DA price effects are more homogeneous within each CfD design, especially when reference prices are held constant. Hourly CfDs mainly affect the lower tail of the DA price distribution, decreasing DA prices in approximately 15% of hours and increasing the frequency of negative prices, but with only marginal effects on mean DA prices.

Figure 7: DA and ID price duration curves in the Baseline and nine CfD scenarios by strike price. The inset reports the number of hours with negative prices.

Table 4: Share of hours with DA and ID market prices equal to, lower than, or higher than the Baseline scenario

|  | Policy | Production-based CfD |  |  |  |  |  |  |  |  |
|----|----|----|----|----|----|----|----|----|----|----|
|  | Reference Price | Hourly | Monthly | Annual |  |  |  |  |  |  |
|  | Strike Price | 20 | 45 | 70 | 20 | 45 | 70 | 20 | 45 | 70 |
| Day-ahead market price | $=$ Baseline | 85.76% | 85.76% | 85.76% | 57.97% | 68.79% | 79.56% | 54.76% | 68.04% | 85.74% |
| $<$ Baseline | 14.19% | 14.19% | 14.19% | 0.01% | 6.06% | 12.62% | 0.01% | 0.00% | 14.19% |  |
| $>$ Baseline | 0.05% | 0.05% | 0.05% | 42.01% | 25.15% | 7.82% | 45.23% | 31.96% | 0.07% |  |
| Intraday market price | $=$ Baseline | 79.77% | 81.58% | 81.92% | 57.46% | 67.76% | 76.80% | 55.18% | 66.13% | 81.42% |
| $<$ Baseline | 5.18% | 5.23% | 5.24% | 19.29% | 15.55% | 11.22% | 19.96% | 16.91% | 5.90% |  |
| $>$ Baseline | 15.05% | 13.19% | 12.84% | 23.24% | 16.69% | 11.98% | 24.87% | 16.97% | 12.67% |  |

Figure 8 reports deviations in mean DA and ID prices relative to the baseline, with detailed numerical values reported in Table 6 in C. For constant CfDs, DA and ID price shifts depend on the difference between the reference and strike prices. Low strike prices increase wind offer prices, generating price plateaus and raising DA prices in a large share of hours. This effect is strongest for monthly and annual CfDs with a strike price of 20 €/MWh. Higher strike prices reduce or reverse this effect by inducing lower or negative wind offer prices. In the ID market, horizontal shifts of supply and demand curves distribute price effects across both increases and decreases. Consequently, average ID price changes remain limited, even though negative ID prices become more frequent and hourly price increases can reach up to 93 €/MWh.

Figure 8: Absolute mean DA and ID market prices in the Baseline scenario and the difference ($\Delta$) of the CfD scenarios’ mean prices to the Baseline.

Price volatility follows the same logic. ID price standard deviations decrease across all CfD scenarios, while DA volatility increases in scenarios that induce more negative DA prices, particularly the hourly CfD and the annual CfD with a high strike price.

##### Dispatch and profits

The effects of production-based CfDs on dispatch are mainly reflected in altered wind curtailment driven by DA market distortions. As shown in Figure 9, the hourly CfD and constant CfDs with a high strike price of 70 €/MWh almost eliminate market-based wind curtailment by inducing low or negative wind offer prices. Conversely, constant CfDs with low strike prices increase the amount of capacity left unsold in the DA market. The strongest effects occur under the annual and monthly CfDs with a strike price of 20 €/MWh, where wind curtailment increases from 6.89 TWh in the baseline to 25.66 TWh and 22.08 TWh, respectively.

Importantly, the decomposition in Figure 9 shows that curtailment increases are driven by unsold DA capacity, while ID market participation reduces wind curtailment across all CfD scenarios. This indicates that, in aggregate, the ID market partly corrects DA-induced inefficiencies by enabling wind generators to sell remaining available capacity. Under the hourly CfD, this correction almost eliminates curtailment, despite stronger buy-back incentives in some hours. Chronological results for the 45 €/MWh strike price, shown in Figure 10 in C, further show that curtailment under constant CfDs follows the temporal pattern of the reference price.

Wind revenue decomposition, shown in Figure 11 in C, indicates that market values are mainly driven by DA revenues, while ID revenues play a minor role. CfD payments claw back revenues above the strike price and compensate revenues below it. As expected, average revenues equal the strike price under the hourly CfD. For monthly and annual CfDs, average revenues deviate from the strike price because payments are decoupled from individual market revenues, indicating heterogeneous wind-unit outcomes that would usually be reflected in different strike prices. Additional results in C show that reduced wind generation is mainly compensated by gas-fired generation, suggesting that higher curtailment may increase emissions. Across technologies, profits mostly follow DA price changes, whereas gas-fired units are more exposed to ID price changes due to their balancing role.

Figure 9: Wind curtailment across the baseline and nine CfD scenarios, decomposed into capacity unsold in the DA market and the marginal ID market impact.

### 5.3 Discussion and Limitations

The results are directly relevant for renewable support mechanisms in Spain, Portugal, and other European markets where production-based support schemes linked to realised market outcomes remain common. The analysed two-way CfD structures resemble recent European designs in which payments depend on actual generation volumes and reference market prices.

##### Policy and market-design Implications

The simulations show that production-based CfDs distort aggregate outcomes in both DA and ID markets, but through different channels. Wind curtailment and generator profits are mainly determined by DA outcomes, whereas ID prices are affected at least as frequently as DA prices, changing in up to 45% of annual hours. These ID price effects are particularly relevant for balancing providers, such as gas-fired power plants. These results imply that the operational effects of CfD policies cannot be assessed from DA outcomes alone. As ID and balancing markets become increasingly important for integrating variable renewable generation, CfD design should be evaluated across the full sequence of short-term markets.

The hourly auction analysis and average wind bids show that ID distortions are mainly driven by DA-induced quantity shifts. Changes in DA offer prices alter DA wind sales, which in turn changes the amount of remaining generation offered in the ID market and the volume demanded to cover DA commitments. Although anticipated CfD payments also affect ID bid prices, these price changes mostly occur at the lower tail of the demand curve and become price-setting only in hours with particularly high reference prices. Therefore, buy-back incentives are not strong enough to increase aggregate wind curtailment. Instead, ID market trades reduce curtailment across all CfD scenarios by partially correcting inefficient DA outcomes, although this correction comes at the cost of distorted ID prices.

Importantly, changing the reference-price period within a production-based CfD redistributes rather than eliminates these operational distortions. Hourly reference prices strongly suppress DA price signals and increase the occurrence of negative prices, whereas monthly and annual reference prices can induce substantial wind curtailment and higher DA prices when the reference price exceeds the strike price. The interaction between the strike price and reference price is therefore critical, and longer reference periods should not be regarded as a general solution to the distortions associated with hourly CfDs.

These distortions have implications for consumer costs, generator profits, and emissions. Mean DA prices, used here as an indicator of consumer costs, increase particularly under constant CfDs when wind generators expect to make difference payments to the government. Such situations become more likely when competitive CfD auctions and declining wind LCOE place downward pressure on strike prices. However, payments collected through CfDs could offset higher wholesale prices if redistributed to consumers through a negative levy. In terms of generator profits, inframarginal technologies benefit from higher DA prices, while storage is negatively affected by higher charging costs and lower price volatility. Gas-fired plants are more exposed to ID price changes because of their balancing role. Finally, when higher wind curtailment is compensated by gas-fired generation, emissions are likely to increase.

Overall, our results extend the literature on DA distortions induced by production-based CfDs by providing quantitative evidence of additional ID market effects. While the aggregate magnitude of these ID effects is limited, they may be relevant for providers and buyers of balancing energy. The findings also strengthen the case for production-independent settlement structures, such as capacity- or capability-based CfDs. Although such designs may create different investment incentives, they can reduce operational distortions in sequential electricity markets by removing CfD-induced virtual marginal costs from DA and ID bidding decisions. From a policy-design perspective, where preserving efficient short-term market signals is an objective, such production-independent settlement structures should therefore be considered. Where production-based CfDs are retained, proposed designs should be stress-tested across plausible combinations of strike prices and reference-price periods and across sequential market stages before implementation. Evaluating CfDs only in terms of revenue stabilisation, investment incentives, or DA outcomes may overlook relevant effects on curtailment, negative prices, ID price formation, and balancing providers.

##### Limitations

This work focuses on the distortion mechanisms induced by production-based CfDs in a simplified sequential DA-ID framework. Several real-market complexities are intentionally neglected to isolate the effects under analysis.

First, the study models one ID auction and does not explicitly represent all six MIBEL ID auctions or continuous ID trading. Including additional ID trading opportunities could increase the ability of wind generators to sell remaining capacity after the first ID auction. Second, balancing markets and imbalance settlement mechanisms are represented only through a simplified ex-post proxy. In practice, participants may benefit from imbalance positions opposite to the system imbalance, which could partially offset some incentives identified in this work. Third, the analysis assumes perfectly competitive and uniform bidding behaviour for the strategic wind portfolio, while all other technologies retain their historical bids. This abstraction helps isolate the CfD effect but may amplify simulated DA-ID price differences relative to real markets. Fourth, constant-reference CfD strategies require wind generators to forecast reference prices. We use baseline market values for this purpose, whereas in practice generators may update expectations throughout the year and account for strategic behaviour by other participants. Finally, the analysis abstracts from investment incentives associated with different CfD designs, which could affect plant location, technology choices, market values, and price volatility. Future work should test the robustness of these findings using multiple weather years, continuously updated reference-price expectations, a more detailed representation of balancing markets and continuous ID trading, and endogenous investment responses to different CfD designs.

## 6 Conclusion and Policy Implications

Contracts for Difference (CfDs) are now the mandatory support scheme for renewables in the European Union (Directive 2024/1711, 2024). CfDs that settle payments based on actual renewable generation are known to distort dispatch decisions with important implications for the efficiency of electricity markets. This paper provides a novel quantitative assessment of these distortions in a sequential electricity market, disentangling their effects on day-ahead (DA) and intraday (ID) auctions. We derive optimal bidding strategies for wind generators under three settings: no production-based CfD, a production-based CfD with an hourly reference price, and a production-based CfD with a constant monthly or annual reference price. Using historical bid data from the Iberian electricity market in 2025, we simulate strategic wind bidding under these designs and quantify their aggregate market impacts across three strike price levels.

The theoretical analysis shows that production-based CfDs affect renewable bidding through two channels. In the DA market, CfD payments alter the opportunity cost of generation and therefore change offer prices. In the ID market, they affect both buy-back incentives and the willingness to sell generation made available by updated forecasts. These distortions arise whenever accepted trades affect not only generation costs but also anticipated CfD payments. By contrast, bids to purchase missing generation and avoid imbalance payments remain unaffected.

The simulation results show that wind curtailment is primarily driven by DA market effects. Hourly production-based CfDs almost eliminate wind curtailment by removing DA price signals, while constant-reference CfDs reduce curtailment when wind generators expect to receive CfD payments. Conversely, curtailment increases when generators expect to make payments to the CfD counterparty, a situation that becomes more likely under lower strike prices. Across all scenarios, ID market activity partly offsets DA-induced curtailment by enabling wind generators to sell remaining available generation.

ID prices, however, are affected at least as frequently as DA prices, changing in up to 45% of annual hours. DA price effects are more homogeneous within each CfD design, while ID prices change in both directions due to vertical and horizontal shifts of ID supply and demand curves. Mean DA prices increase by up to 10 €/MWh, whereas ID prices show more limited average effects but larger hourly deviations, including more frequent negative prices and increases of up to 93 €/MWh. Taken together, these results show that changing the reference-price period within a production-based CfD redistributes rather than eliminates operational distortions: different designs shift the effects across curtailment, negative prices, and DA and ID price formation, with their magnitude depending critically on the relationship between the strike and reference prices.

The identified distortions also affect generator profitability and system outcomes. Inframarginal generators’ profits generally follow DA price changes, while gas-fired power plants are more exposed to ID price effects due to their balancing role. Higher wind curtailment is mainly compensated by gas-fired generation, suggesting potential emission increases. CfD payments claw back revenues above the strike price and compensate revenues below it, but average revenues under monthly and annual CfDs deviate from strike prices because settlement is decoupled from individual market revenues.

From a policy perspective, the results support the case for production-independent CfD designs, such as capacity- or capability-based contracts, which decouple settlement from physical generation and avoid introducing virtual marginal costs into short-term bidding. Where preserving efficient short-term market signals is a policy objective, such settlement structures should therefore be considered alongside conventional production-based designs. Where production-based CfDs are retained, policymakers should assess proposed contracts across plausible combinations of strike prices and reference-price periods rather than treating the reference period as an isolated design choice. In addition, their operational effects should be evaluated across sequential DA, ID, and, where relevant, balancing markets, since focusing on DA outcomes alone may overlook substantial downstream distortions. As renewable penetration increases and ID markets become more important for balancing variable generation, these operational distortions should be carefully considered in the design of future renewable support schemes and private hedging instruments such as power purchase agreements. More broadly, CfD evaluation should complement conventional objectives such as investment de-risking and revenue stabilisation with an explicit assessment of short-term market efficiency. Future work should extend the analysis to multiple weather years, continuous ID and balancing markets, and strategic multi-agent bidding behaviour.

## CRediT authorship contribution statement

Silke Johanndeiter: Conceptualization, Methodology, Formal analysis, Visualization, Writing - Original Draft. Ricardo Faia: Conceptualization, Methodology, Software, Data curation, Visualization, Writing - Original Draft. Fernando Lezama: Conceptualization, Methodology, Software, Formal analysis, Writing - Original Draft. Zita Vale: Validation, Resources, Writing – review & editing,

## Data availability statement

Data will be made available on request.

## Acknowledgements

The authors acknowledge the work facilities and equipment provided by GECAD research center (UID/00760/2025, DOI https://doi.org/10.54499/UID/00760/2025) to the project team. Ricardo Faia is supported by FCT with grant 2024.10380.CEECIND and Fernando Lezama by FCT with grant 2024.11606.CEECIND. Silke Johanndeiter’s contribution to this paper has been funded by the project REWARDS, which receives funding from the German Federal Ministry for Economic Affairs and Energy (BMWE) under funding reference numbers 03EI1083A, 03EI1083B, 03EI1083C, 03EI1083D.

## Declaration of generative AI and AI-assisted technologies in the manuscript preparation process

During the preparation of this work, the authors used ChatGPT and Claude to support data visualisation code and language proofing. The authors reviewed and edited the output as needed and take full responsibility for the content of the published article.

## Appendix A Theory: Additional material

### A.1 Numerical examples

The underlying logic of the buy-back strategy can be illustrated using a simple numerical example. Consider a power plant that sells $q_{t}^{DA}=1\,\text{MWh}$ in the DA market at $p_{t}^{DA}=50\,€{}/\text{MWh}$ and has marginal generation costs of $c=1\,€{}/\text{MWh}$. If the plant does not adjust its position in the ID market and physically generates the committed energy, its profit without a CfD is

$$1\,\text{MWh}\cdot(50-1)\,€{}/\text{MWh}=49\,€{}.$$

Suppose instead that the plant buys back $1\,\text{MWh}$ in the ID market at $p_{t}^{ID}=0.9\,€{}/\text{MWh}$ and curtails physical output. It still receives the DA revenue but avoids generation costs, so its profit becomes

$$1\,\text{MWh}\cdot(50-0.9)\,€{}/\text{MWh}=49.1\,€{}.$$

The plant therefore benefits from buying back its DA commitment whenever $p_{t}^{ID}<c$.

The example can be extended to a production-based hourly CfD. Consider the same DA sale, DA price and marginal cost, and assume a strike price of $S=30\,€{}/\text{MWh}$. Since the hourly reference price is $p_{t}^{DA}=50\,€{}/\text{MWh}$, the plant pays $p_{t}^{DA}-S=20\,€{}/\text{MWh}$ to the CfD counterparty for each MWh physically generated. If the plant generates the DA commitment and does not trade in the ID market, its profit is

$$1\,\text{MWh}\cdot(50-1+30-50)\,€{}/\text{MWh}=29\,€{}.$$

Now assume that the updated ID forecast is $\hat{Q}_{t}^{ID}=1.1\,\text{MWh}$, so the plant has an additional $0.1\,\text{MWh}$ available for ID sales. Selling this additional energy is profitable only if the ID price covers both marginal generation costs and the additional CfD payment obligation. The marginal profit from selling $0.1\,\text{MWh}$ in the ID market is

$$0.1\,\text{MWh}\cdot(p_{t}^{ID}-c+S-p_{t}^{DA}).$$

For example, if $p_{t}^{ID}=21.1\,€{}/\text{MWh}$, the additional profit is

$$0.1\,\text{MWh}\cdot(21.1-1+30-50)\,€{}/\text{MWh}=0.01\,€{}.$$

Hence, additional ID sales are profitable when $p_{t}^{ID}>c-S+p_{t}^{DA}=21\,€{}/\text{MWh}$.

The same threshold determines the buy-back strategy. If the plant buys back $1\,\text{MWh}$ in the ID market and curtails physical output, it keeps the DA revenue but avoids both generation costs and the CfD payment. For an ID price of $p_{t}^{ID}=20.9\,€{}/\text{MWh}$, its profit becomes

$$1\,\text{MWh}\cdot(50-20.9)\,€{}/\text{MWh}=29.1\,€{}.$$

This is higher than the $29\,€{}$ obtained by physically generating the DA commitment. Therefore, the plant benefits from buying back its DA commitment whenever $p_{t}^{ID}<c-S+p_{t}^{DA}=21\,€{}/\text{MWh}$.

If the strike price is higher than the reference price, the direction of the CfD payment changes. For example, with $S=70\,€{}/\text{MWh}$ and $p_{t}^{DA}=50\,€{}/\text{MWh}$, the plant receives $20\,€{}/\text{MWh}$ for each MWh generated. In that case, buying back the DA commitment is profitable only if the ID price is below

$$c-S+p_{t}^{DA}=1-70+50=-19\,€{}/\text{MWh}.$$

Thus, the ID price must be sufficiently negative to compensate the plant for the foregone positive CfD payment.

For a production-based CfD with a constant reference price, the same logic applies after replacing the hourly DA reference price $p_{t}^{DA}$ by the expected constant reference price $\hat{v}_{\tau}$. The buy-back threshold is therefore $p_{t}^{ID}<c-S+\hat{v}_{\tau}$. The same numerical values as in the hourly example are obtained only if $\hat{v}_{\tau}=50\,€{}/\text{MWh}$; if instead $\hat{v}_{\tau}=30\,€{}/\text{MWh}$ and $S=30\,€{}/\text{MWh}$, the CfD payment is zero and the buy-back threshold reduces to $p_{t}^{ID}<c$.

### A.2 Derivations of price thresholds for bidding strategies

#### A.2.1 No production-based CfD

##### Case 1: ID forecast is higher than DA sales

If $\hat{Q}_{t}^{ID}\geq q_{t}^{DA}$, the imbalance term is zero for additional ID sales. For an ID offer $(q_{n},p_{n})^{S,ID}$, expected profits are

$$\hat{\Pi}_{t}^{ID,\text{none}}=q_{n}p_{n}+q_{t}^{DA}p_{t}^{DA}-(q_{t}^{DA}+q_{n})c.$$

Therefore,

$$\frac{\partial\hat{\Pi}_{t}^{ID,\text{none}}}{\partial q_{n}}=p_{n}-c,$$

so selling additional generation is profitable when $p_{n}\geq c$. The optimal ID offer is therefore $(q_{1},p_{1})^{S,ID}=(\hat{Q}_{t}^{ID}-q_{t}^{DA},c)$.

For an ID buy-back bid, profits increase when the cost of buying energy ID is lower than the avoided generation cost:

$$-q_{n}p_{n}+q_{n}c>0\quad\Leftrightarrow\quad p_{n}<c.$$

Thus, the buy-back bid is $(q_{1},p_{1})^{D,ID}=(-q_{t}^{DA},c)$.

##### Case 2: ID forecast is lower than DA sales

If $\hat{Q}_{t}^{ID}<q_{t}^{DA}$, the plant can first buy the missing generation, $q_{1}=\hat{Q}_{t}^{ID}-q_{t}^{DA}<0$, to avoid imbalance payments. This bid is profitable when

$$(\hat{Q}_{t}^{ID}-q_{t}^{DA})p_{n}+q_{t}^{DA}p_{t}^{DA}-\hat{Q}_{t}^{ID}c$$ $$>q_{t}^{DA}p_{t}^{DA}-\hat{Q}_{t}^{ID}c+(\hat{Q}_{t}^{ID}-q_{t}^{DA})\hat{p}_{t}^{imb}$$ $$\Leftrightarrow p_{n}<\hat{p}_{t}^{imb}.$$

Hence, the missing-generation bid is $(q_{1},p_{1})^{D,ID}=(\hat{Q}_{t}^{ID}-q_{t}^{DA},\hat{p}_{t}^{imb})$.

After the missing generation has been bought, the plant may also buy back the remaining DA commitment. The remaining buy-back quantity is $q_{2}=-\hat{Q}_{t}^{ID}$. This is profitable when

$$-\hat{Q}_{t}^{ID}p_{2}+\hat{Q}_{t}^{ID}c>0\quad\Leftrightarrow\quad p_{2}<c.$$

Thus, the second ID demand bid is $(q_{2},p_{2})^{D,ID}=(-\hat{Q}_{t}^{ID},c)$.

#### A.2.2 Production-based CfD with hourly reference price

Under the hourly production-based CfD, the same missing-generation bid applies because buying missing generation avoids imbalance payments but does not change the CfD settlement margin. For $q_{1}=\hat{Q}_{t}^{ID}-q_{t}^{DA}<0$:

$$(\hat{Q}_{t}^{ID}-q_{t}^{DA})p_{n}+q_{t}^{DA}p_{t}^{DA}-\hat{Q}_{t}^{ID}(c-S+p_{t}^{DA})$$ $$>q_{t}^{DA}p_{t}^{DA}-\hat{Q}_{t}^{ID}(c-S+p_{t}^{DA})+(\hat{Q}_{t}^{ID}-q_{t}^{DA})\hat{p}_{t}^{imb}$$ $$\Leftrightarrow p_{n}<\hat{p}_{t}^{imb}.$$

Hence, the missing-generation bid remains $(q_{1},p_{1})^{D,ID}=(\hat{Q}_{t}^{ID}-q_{t}^{DA},\hat{p}_{t}^{imb})$.

The buy-back bid, however, is affected by CfD payments because buying energy ID allows the plant to avoid physical generation and therefore avoid or forego CfD payments. For the remaining buy-back quantity $q_{2}=-\hat{Q}_{t}^{ID}$, buying back is profitable when

$$-\hat{Q}_{t}^{ID}p_{2}+\hat{Q}_{t}^{ID}(c-S+p_{t}^{DA})>0\quad\Leftrightarrow\quad p_{2}<c-S+p_{t}^{DA}.$$

Thus, the hourly CfD buy-back bid is $(q_{2},p_{2})^{D,ID}=(-\hat{Q}_{t}^{ID},c-S+p_{t}^{DA})$.

#### A.2.3 Production-based CfD with constant reference price

The derivation for the constant production-based CfD is identical to the hourly case after replacing $p_{t}^{DA}$ by $\hat{v}_{\tau}$. Hence, the buy-back threshold becomes $p_{2}<c-S+\hat{v}_{\tau}$, while the missing-generation bid remains priced at $\hat{p}_{t}^{imb}$.

## Appendix B Method: Detailed unit classification algorithm

The algorithm resolves unit classifications by sequentially querying the official databases of the Iberian market and system operators:

1.  1. OMIE (Operador del Mercado Ibérico de Energía) unit and agents registration lists.

2.  2. REE (Red Eléctrica de España) programming unit registries.

3.  3. REN (Redes Energéticas Nacionais) Portuguese market agents list.

For each unit in the simulation dataset, the algorithm executes the following sequence:

- 1. OMIE Registry Mapping: If the unit code is present in the OMIE unit database, classification is determined using a keyword-matching pipeline over the official OMIE technology (TECNOLOGIA), unit type (TIPO_UNIDAD), and description (DESCRIPCION) fields.

- 2. REE Registry Mapping: If the unit is not resolved via OMIE but is registered in Spain’s REE database, it is classified using REE’s production type (TIPO_PRODUCCION), unit type (TIPO_UP), and short/long descriptions.

- 3. REN Registry Mapping: For Portuguese units not registered in the Spanish databases, the algorithm queries the REN database, separating assets by regime—Special Regime (primarily renewable/cogeneration) and Ordinary Regime (large hydro and thermal units), using their operational type (Tipo) and description.

- 4. Fallback and Imputation: Units not matching any operator database default to their legacy classifications. Bids from consumer units are mapped to LOAD, while offers from producer units are mapped to “Unknown Sellers”.

The classification categories are mapped using specific textual heuristics:

- 1. Solar Differentiation: Solar units are classified as Solar CSP if their database record contains keywords like SOLAR TÉRMICA, CSP, or TERMOSOLAR. Other solar units are classified as Solar PV large, unless the description contains residential keywords (RESIDENCIAL or AUTOCONSUMO), in which case they are classified as Solar PV residential.

- 2. Hydro and Pumped Storage (PHS) Separation: Hydraulic units containing pumping keywords (BOMBEO or BOMBAGEM) are mapped to storage categories. If the transaction type is a buy bid, they are classified as PHS Charge (or Batteries Charge if battery keywords are found), otherwise they are classified as PHS Discharge (or Batteries Discharge). Standard hydraulic units containing flow keywords (PASADA or FLUYENTE) are classified as Run-of-River (ROR), while standard reservoirs are classified as Hydro Discharge.

- 3. Combined Cycle Gas: Mapped to Gas based on keywords such as CICLO COMBINADO, GAS NATURAL, or specific plant designations.

- 4. Thermal Renewables & Non-Renewables: Renewables containing biomass or biogas keywords map to Biomass and Biofuel, while others default to Others renewable. Non-renewable thermal units (coal, fuel oil, waste) map to Others non-renewable and units whose records contain the keyword Nuclear are classified as Nuclear.

## Appendix C Additional Results

Table 5: Most extreme intraday price deviations from Baseline by scenario.

|  | Day-ahead market | Intraday market |  |  |  |  |  |  |
|----|----|----|----|----|----|----|----|----|
| Scenario | Period | $p_{\text{Baseline}}$ | $p$ | $\Delta p$ | Period | $p_{\text{Baseline}}$ | $p$ | $\Delta p$ |
|  |  | (€/MWh) | (€/MWh) | (€/MWh) |  | (€/MWh) | (€/MWh) | (€/MWh) |
| Hourly CfD |  |  |  |  |  |  |  |  |
| SP = 20 | 3329 | $-$0.01 | $-$15.00 | $-$14.99 | 7218 | 0.00 | 92.64 | 92.64 |
| SP = 45 | 3329 | $-$0.01 | $-$15.00 | $-$14.99 | 4785 | 0.00 | 80.54 | 80.54 |
| SP = 70 | 3329 | $-$0.01 | $-$15.00 | $-$14.99 | 4785 | 0.00 | 80.54 | 80.54 |
| Monthly CfD |  |  |  |  |  |  |  |  |
| SP = 20 | 1336 | 0.00 | 82.23 | 82.23 | 693 | 133.85 | 61.18 | $-$72.67 |
| SP = 45 | 1237 | 0.00 | 57.23 | 57.23 | 717 | 115.00 | 36.18 | $-$78.82 |
| SP = 70 | 1096 | 0.00 | 32.23 | 32.23 | 717 | 115.00 | 11.18 | $-$103.82 |
| Annual CfD |  |  |  |  |  |  |  |  |
| SP = 20 | 122 | 0.00 | 40.67 | 40.67 | 2060 | 148.00 | 40.67 | $-$107.33 |
| SP = 45 | 122 | 0.00 | 15.67 | 15.67 | 717 | 115.00 | 15.67 | $-$99.33 |
| SP = 70 | 2602 | 0.00 | $-$9.33 | $-$9.33 | 4785 | 0.00 | 80.54 | 80.54 |

Table 6: Overview of key numerical results by scenario

| Scenario |  | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|----|----|----|----|----|----|----|----|----|----|----|----|----|
| Policy |  | Historical Baseline | Production-based CfD |  |  |  |  |  |  |  |  |  |
| Strike price |  | – | – | 20 | 45 | 70 | 20 | 45 | 70 | 20 | 45 | 70 |
| Reference price |  | – | – | Hourly | Monthly | Annual |  |  |  |  |  |  |
| $\bar{p}^{DA}$ | (€/MWh) | 48.30 | 47.49 | 47.04 | 47.04 | 47.04 | 57.93 | 51.62 | 48.02 | 58.47 | 51.22 | 47.06 |
| $\sigma_{p}^{DA}$ | (€/MWh) | 43.04 | 43.31 | 43.83 | 43.83 | 43.83 | 37.17 | 40.42 | 43.04 | 34.43 | 39.60 | 43.80 |
| $\bar{p}^{ID}$ | (€/MWh) | 64.30 | 64.04 | 65.57 | 65.23 | 65.10 | 64.85 | 63.50 | 63.81 | 64.82 | 63.21 | 65.06 |
| $\sigma_{p}^{ID}$ | (€/MWh) | 47.44 | 47.67 | 46.58 | 46.64 | 46.72 | 44.53 | 46.19 | 47.07 | 44.31 | 46.91 | 46.73 |
| ID Volume | (TWh) | 33.74 | 29.23 | 27.20 | 27.07 | 27.05 | 31.69 | 30.80 | 28.74 | 31.54 | 31.06 | 27.16 |
| Wind curtailment | (TWh) | 6.29 | 6.89 | 0.18 | 0.05 | 0.03 | 22.08 | 10.89 | 2.35 | 25.66 | 16.48 | 0.15 |
| Capacity unsold DA | (TWh) | 6.19 | 8.38 | 0.81 | 0.81 | 0.81 | 22.99 | 12.24 | 3.82 | 26.39 | 17.65 | 1.00 |
| Marginal ID impact | (TWh) | 0.10 | -1.49 | -0.63 | -0.75 | -0.78 | -0.92 | -1.36 | -1.47 | -0.73 | -1.17 | -0.85 |

Figure 10: Hourly quantities cleared in the DA and ID markets, wind curtailment, and reference prices for the 45 €/MWh strike price.

Figure 11: Wind revenues per MWh generated across the baseline and nine CfD scenarios, decomposed into market revenues and CfD settlement payments.

Figure 12: Total generation mix for the Baseline and CfD scenarios with a strike price of 45 €/MWh.

Figure 13: Profits by technology decomposed into DA and ID revenues and generation costs

## Notes

1.  We define market-based curtailment as available output that is not dispatched because the corresponding offer is not cleared in the market or DA commitments are curtailed in favour of ID buy-backs. Curtailment due to grid congestion is not considered in our framework.
