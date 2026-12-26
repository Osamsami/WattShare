# Optional electricity profiles

The input source was Ausgrid's Solar Home Electricity Data, 2010–2011. See the [publisher](https://www.ausgrid.com.au/about-us/about-ausgrid/research-data-sets) and the [IEEE PES listing](https://ieee-pes-data-sharing.org/datasets/detail/5795a399-f06e-4747-b518-cb9d961616a2). The reviewed extract came from a mirror at revision `198206d57449f244dd505a672919551e2ea204ff`, source blob `c07c504c312360fb9e8d8bc33640166383f089c4`.

Redistribution rights for the extract have not been established. No raw records, profile rows or source archives are supplied. Use the synthetic model unless you have authorized access to the input.

## Local file format

1. Select 1–7 July 2010, using the first 48 complete source profiles (IDs 1 through 48 in the reviewed extract). Reject incomplete half-hour series. Use no imputation.
2. Sum each consecutive pair of half-hour kWh readings. Demand is general consumption plus controlled load where reported. Solar production is gross generation.
3. Write `data/household-hourly.csv` with the following header and 8,064 rows. Use a 1-based home index, ISO dates and hours 0–23. Sort by home, date and hour. The model reads each home's series in row order.

```text
home_id,source_customer,date,hour,demand_kwh,pv_kwh
```

The complete input has 168 hours per home. The default comparison uses the first 32 homes and the first 48 hours. All original homes had solar generation. The scenario masks generation at some homes to represent a hypothetical mix. Batteries, prices, positions, trades and post-trade grid imports are simulated.
