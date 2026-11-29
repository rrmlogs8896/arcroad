# Pre-registration: fuelstudy-v1 (what the extra distance costs a rider in fuel)

Written before the first run (29 November 2026). Nothing below is tuned after seeing results.

## Question
On the latest OpenStreetMap extract, for every crossing point the area table already measures, how much
extra distance does the road layout add, and what does that cost in petrol per crossing and per year for a
two-wheeler rider and for a car driver?

## Inputs (all fixed now)
1. Points: pipeline/pairing.py run_pairing with the V10 config over the declared HMDA box, exactly as
   areascan-v1. Routed points only (no different-component pairs).
2. Extra distance per point: network_m minus straight_m. Points where this is negative are dropped and
   counted.
3. Fuel use and price: the same values as the public cost calculator, so the site carries one set only.
   Petrol two-wheeler 50 km a litre, petrol car 16 km a litre, petrol Rs 116.15 a litre (Hyderabad,
   16 October 2026). A price refresh is a separate, declared change, never done inside this job.
4. A year: 2 crossings a day, 300 days, as the calculator's default.

## Outputs
- For all points and for each named area (the areascan rules: nearest named place within 3 km, at least
  30 points): median, 25th, 75th and 90th percentile of extra km, rupees per crossing and rupees per year,
  for each vehicle.
- Peak memory of the job.

## Checks
1. Driven check: the median extra km of the 10 driven passes in web/cost/baselines.json is 1.31 km. If the
   model's all-points median is more than 3 times that, or less than a third of it, the run is reported as
   failing the check, and its rupee figures are not used.
2. Stability: the job runs on 29 and 30 November. Any area whose median extra km moves more than 10%
   between the two nights is reported as unstable.

## What this does not say
It does not count how many people cross at any point, so it gives a cost per crossing and per regular
rider, never a city total. Time cost, wear and tax share stay in the calculator, not in this job.

## Publication
Output is a candidate, not published. Any figure reaches the site only after review and Rohit's go.
