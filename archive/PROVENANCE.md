# Provenance

`nrg_stk_gasm-closing.tsv.gz` (sha256 1a789a5285cf6e4434de3d414231bdd2ae0a0645e4e5740ab59396948d9f145e): Eurostat's table "Gas products stock levels - monthly data" (nrg_stk_gasm, https://doi.org/10.2908/NRG_STK_GASM), closing stock on national territory (STKCL_NAT) of natural gas (G3000) in terajoules (gross calorific value), from January 2016. Taken from its API on 27 December 2026 with User-Agent `DataHub (+https://datahub.io)`. It is a snapshot; the scheduled job updates `data/` only.

Licence: Eurostat allows reuse, commercial or not, with credit (https://ec.europa.eu/eurostat/help/copyright-notice). This dataset is CC BY 4.0. Eurostat is not responsible for the result.

Changes made: terajoules divided by 3,600 to give terawatt hours; five-year averages worked out; the EU total from January 2019 to February 2021, which Eurostat leaves blank, added up from its members; a zero printed for Spain in August 2026 treated as no figure, and the EU total for that month left out; places that hold almost no gas, or no longer report, left out; averages that cross a change in the way gas is counted (Netherlands, Denmark, EU) left blank; Greece coded GR.
