# WattShare

A NetLogo semester project by **Osam Sami and Haris Khan**. We studied how much grid electricity a neighborhood imports when nearby homes can trade surplus solar energy.

## Run the synthetic model

Use NetLogo 7.0.4. The simulation runs offline. On Windows, specify a local directory because the GitHub repository name ends in a period.

```sh
git clone https://github.com/Osamsami/WattShare..git WattShare
cd WattShare
```

1. Open [model/WattShare.nlogox](model/WattShare.nlogox). Keep 32 homes, 60% solar, 40% storage, a trade radius of 24 and seed 42.
2. Press **Setup**, then **1 hour** to step through the model. Roof panels identify solar homes. Yellow arrows show actual transfers between agents.
3. Stop the continuous run before pressing **Compare 48h**. This resets the scenario, compares trading off and on, and leaves trading on.

Homes consume their own power and use ideal batteries first. Buyers seek nearby sellers whose asking price they accept. The grid covers residual demand. The model excludes physical distribution limits, losses and real tariff rules.

## Measured simulation outputs

| 48-hour scenario | Trading off | Trading on | Reduction in grid imports |
|---|---:|---:|---:|
| Synthetic, default settings | 964.854 kWh | 786.123 kWh | 178.731 kWh (18.52%) |
| Meter inputs, start day 1 | 1,680.722 kWh | 1,657.192 kWh | 23.530 kWh (1.40%) |

Each row compares two runs of one scenario. Demand and generation differ between rows. These are simulated outcomes for a fixed seed. They do not predict real household savings.

## Check the results

Run the standard-library verifier with Python 3.10 or later. The Windows example uses NetLogo's bundled Java runtime.

```powershell
python verify.py "C:\Program Files\NetLogo 7.0.4"
```

The script runs two matched cases, eight boundary cases and one comparison-button case. It checks the energy balance, scenario settings and aggregate grid imports. The optional [meter-input model](model/WattShare-RealData.nlogox) needs a separately authorized [local input file](data/SOURCE.md). Add `--measured` only after preparing that file.

To export a synthetic view, create a local `results` directory beside `model` and run the `exportView` BehaviorSpace experiment. Its setup steps forward seven hours and exports the view. Household inputs and generated outputs stay outside Git.
