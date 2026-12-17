# Shared data access

[Burnament/data_supply](https://github.com/Burnament/data_supply) is the canonical
commons for shared source discovery, the twelve-model requirements, bounded reads and
subset provenance. Models own native transformations, not independent copies of the
entire source lake. Administration orchestrates; analytics owns benchmark evaluation.

Pin a reviewed data-commons commit in the model environment and `config/model.json`.
Do not add a floating Git dependency to production runs:

```sh
pip install "burnament-data-supply[streams] @ git+https://github.com/Burnament/data_supply.git@FULL_REVIEWED_SHA"
burnament-data requirements --model YOUR_REGISTERED_MODEL_ID
burnament-data plan --source 3dep --bbox -105.31 40.01 -105.30 40.02
```

The uppercase values are placeholders, not executable provenance. For a new model,
register its reviewed requirements in the commons before expecting a requirements
lookup to work. Source streams expose bounded raster windows, lazy weather subsets,
Fire VASE comparison rows and FIRED reference polygons. Native engines may require
materializing an approved event subset; record that transformation and reuse it by
content hash. Never silently download source ZIPs, annual grids or a whole lake.

Keep observations and final-normalized Fire VASE traits in the evaluation role.
Forecast inputs must respect the information cutoff. Preserve missing dates, time
support, source resolution, units, nodata and any regional fuel crosswalk. Commons
receipts are not model acceptance or permission to redistribute upstream data.

See [streaming interfaces](https://burnament.github.io/data_supply/streams/),
[source rights/status](https://burnament.github.io/data_supply/sources/) and
[the data inventory](https://burnament.github.io/data_supply/requirements/).
