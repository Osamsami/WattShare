# WattShare — Peer-to-Peer Solar Energy Trading

WattShare is an agent-based simulation of a neighborhood where households can share surplus solar energy with nearby homes instead of relying entirely on the electricity grid.

We built this project for our Agent-Based Modelling course to explore how local energy trading, battery storage and household consumption affect grid electricity demand. The simulation is implemented in NetLogo.

## How it works

- Households generate and consume electricity throughout the day.
- Homes with batteries can store surplus solar energy for later use.
- Buyers look for nearby sellers within a configurable trading radius and trade when they accept the seller's price.
- The electricity grid supplies any remaining demand.

The model tracks energy generation, consumption, local trades, battery storage and grid imports. Solar panels identify generating households; yellow arrows visualize energy transfers.

## Models

| Model | Description |
| --- | --- |
| [WattShare.nlogox](model/WattShare.nlogox) | Synthetic households with configurable solar and battery adoption. |
| [WattShare-RealData.nlogox](model/WattShare-RealData.nlogox) | Uses separately supplied household meter inputs. See the [data requirements](data/SOURCE.md). |

## Simulation results

The table compares grid electricity imported over 48 hours with trading disabled and enabled for the same scenario and seed.

| Scenario | Trading off | Trading on | Reduction |
| --- | ---: | ---: | ---: |
| Synthetic households | 964.854 kWh | 786.123 kWh | 18.52% |
| Household meter inputs | 1,680.722 kWh | 1,657.192 kWh | 1.40% |

The synthetic model uses 32 homes, 60% solar adoption, 40% storage adoption, a trading radius of 24 and seed 42. The meter-input comparison uses start day 1. These are separate scenarios with different generation and consumption profiles.

These results describe simulated grid imports, not actual household savings. The model uses ideal batteries and does not account for distribution losses, physical grid constraints or real electricity tariffs.

## Getting started

1. Install [NetLogo](https://ccl.northwestern.edu/netlogo/) 7.0.4.
2. Download or clone this repository into a local folder named `WattShare`.
3. Open `model/WattShare.nlogox` in NetLogo.
4. Press **Setup**, then run the simulation or press **1 hour** to step through it.
5. Stop the continuous run and use **Compare 48h** to compare trading on and off. This resets the scenario and leaves trading enabled.

### Verifying results

With Python 3.10 or later, run the following from the repository root (adjust the NetLogo installation path if necessary):

```powershell
python verify.py "C:\Program Files\NetLogo 7.0.4"
```

The verifier checks energy balance, matched scenarios, boundary cases, the comparison button and aggregate grid imports. The meter-input model requires an authorized local input file; see [data/SOURCE.md](data/SOURCE.md) before using the optional `--measured` argument.

To export a synthetic view, create a local `results` directory next to `model` and run the `exportView` BehaviorSpace experiment. Raw household inputs and generated exports are not included in Git.

## Contributors

- Osam Sami
- Haris Khan

Agent-Based Modelling semester project, COMSATS University Islamabad, Wah Campus.
