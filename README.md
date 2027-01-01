# WattShare

WattShare is a NetLogo simulation of peer-to-peer solar energy trading. It compares how much electricity a neighborhood imports from the grid when households can trade surplus solar energy and when they cannot.

[Model views](#model-views) · [Simulation results](#simulation-results) · [Run the models](#run-the-models) · [Verification](#verification)

## Model views

### Synthetic households

![NetLogo view of the synthetic WattShare neighborhood after seven simulated hours](assets/wattshare-synthetic.png)

[WattShare.nlogox](model/WattShare.nlogox) generates household demand and solar production. The interface controls household count, solar and battery adoption, weather and trading radius.

### Household meter inputs

![NetLogo view of the WattShare meter-input neighborhood after thirteen simulated hours](assets/wattshare-meter-input.png)

[WattShare-RealData.nlogox](model/WattShare-RealData.nlogox) reads hourly demand and solar generation from a local file derived from Ausgrid household profiles. Household locations, solar adoption, batteries, prices and trades are simulated. The image shows the model's simulated neighborhood. See the [input source and local file format](data/SOURCE.md).

## How it works

- Households generate and consume electricity throughout the day.
- Homes with batteries can store surplus solar energy for later use.
- Buyers look for nearby sellers within a configurable trading radius and trade when they accept the seller's price.
- The electricity grid supplies any remaining demand.

The model tracks energy generation, consumption, local trades, battery storage and grid imports. Solar panels identify generating households; yellow arrows visualize energy transfers.

## Simulation results

The table compares grid electricity imported over 48 hours with trading disabled and enabled for the same scenario and seed.

| Scenario | Trading off | Trading on | Reduction |
| --- | ---: | ---: | ---: |
| Synthetic households | 964.854 kWh | 786.123 kWh | 18.52% |
| Household meter inputs | 1,680.722 kWh | 1,657.192 kWh | 1.40% |

The synthetic model uses 32 homes, 60% solar adoption, 40% storage adoption, a trading radius of 24 and seed 42. The meter-input comparison uses start day 1 and seed 42. Compare the trading modes within each scenario. The two scenarios have different demand and generation profiles.

The reductions describe grid imports in these runs. The model uses ideal batteries and omits distribution losses, physical grid constraints and real electricity tariffs. The reported percentages depend on the scenarios and cannot estimate household bill savings.

## Run the models

1. Install [NetLogo](https://ccl.northwestern.edu/netlogo/) 7.0.4.
2. Download or clone this repository into a local folder named `WattShare`.
3. Open `model/WattShare.nlogox` in NetLogo.
4. Press **Setup**, then run the simulation or press **1 hour** to step through it.
5. Stop the continuous run and use **Compare 48h** to compare trading on and off. This resets the scenario and leaves trading enabled.

For the meter-input model, prepare the [local CSV](data/SOURCE.md) before opening `model/WattShare-RealData.nlogox`. Press **Setup**, then use the same controls. The model stops when the recorded week ends.

## Verification

With Python 3.10 or later, run the following from the repository root (adjust the NetLogo installation path if necessary):

```powershell
python verify.py "C:\Program Files\NetLogo 7.0.4"
```

The verifier checks energy balance, matched scenarios, boundary cases, the comparison button and aggregate grid imports. Run it again with `--measured` to check the meter-input model after preparing the CSV.

Both images above come from the models' `exportView` BehaviorSpace experiments. To reproduce them, create a local `results` directory next to `model` and run that experiment for each model.

## Contributors

- Osam Sami

Agent-Based Modelling semester project, COMSATS University Islamabad, Wah Campus.
