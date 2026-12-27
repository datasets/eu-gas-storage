EU countries had 869 terawatt hours of natural gas in store at the end of October 2026, less than at the start of any winter since at least 2016. That is 18% below the average of the five years before. This dataset shows how much gas the EU and 21 countries hold at the end of each month.

## What stands out

- **The EU had less gas in store than in October 2021**, just before the energy crisis, when it held 907 terawatt hours.
- **Germany had 148 terawatt hours, a third less than usual** and its lowest October figure since at least 2016.
- **Slovakia and Belgium were about 40% below average.** Italy and Poland were close to normal.
- **France had 86 terawatt hours at the end of November**, a quarter less than usual.
- **Stores fill in summer and empty in winter.** The EU's are usually fullest in October and emptiest in March.

"Usual" is the average for the same month in the five years before.

## Data

`data/monthly.csv`: one row per country and month since January 2016 (Serbia since 2017), with the gas in store at the end of the month, the average for the same month in the five years before, and the gap between them. Averages start in 2021, but in 2024 for the Netherlands and in 2026 for Denmark and the EU.

## Caveats

- **Amounts, not percent full.** Eurostat does not give the size of the stores.
- **Gas is counted where it lies**, not by who owns it. Some countries store gas for their neighbours.
- **Liquefied gas in port tanks counts too.** The gas that must stay underground to keep pressure up is left out.
- **Older figures for the Netherlands (to 2018) and Denmark (to 2020) seem to include that gas**: both drop sharply in a single January. This lifts the EU total in those years too, by up to about 90 terawatt hours, so we give no averages that reach back that far. The EU's low in October 2026 does not depend on it: without the two countries it is still the lowest October since 2016.
- **The five-year average includes 2021**, a low year.
- **Spain and the EU have no figure for August 2026**: Eurostat prints a zero for Spain, which we leave out.
- **Eurostat gives no EU total from January 2019 to February 2021**; we added up its members.
- **We start in 2016** because Dutch figures before September 2015 leave out most of the gas.
- **Not covered:** the United Kingdom and Ukraine, which no longer report, and countries that store hardly any gas.
- **The newest months are provisional** and some countries report later than others.

## Source and licence

Eurostat, [Gas products stock levels, monthly](https://doi.org/10.2908/NRG_STK_GASM), retrieved 27 December 2026. Eurostat [allows reuse](https://ec.europa.eu/eurostat/help/copyright-notice), commercial or not, with credit; this dataset is CC BY 4.0. We converted the units and worked out the averages; Eurostat is not responsible for the result.

See also [EU gas imports](https://datahub.io/core/eu-gas-imports), [US natural gas in storage](https://datahub.io/core/us-natural-gas-storage), [natural gas prices](https://datahub.io/core/natural-gas) and [energy prices for EU households](https://datahub.io/core/eu-household-energy-prices).

## Upkeep

Updated monthly: Eurostat publishes around the middle of each month, with the EU total for two months earlier and many countries a month sooner. A job fetches and checks the figures.
