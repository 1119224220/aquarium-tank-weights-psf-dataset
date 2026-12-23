# Standard Aquarium Tank Dimensions, Weights & Floor Load (PSF) Dataset

Clean CSV and JSON specifications for **20 standard US glass aquariums (2.5 to 210 gallons)** based on manufacturer outside-frame figures, paired with calculated metric dimensions, footprint area, wet substrate weight, and footprint pounds-per-square-foot (PSF) floor loading.

- **Interactive tank, substrate & stocking planner (with 1-click Reddit Markdown export)**: [Finpado Aquarium Calculator](https://finpado.net/)
- **Detailed structural floor load & joist guide**: [Aquarium Floor Load: 40 to 125 Gallon Weight and PSF](https://finpado.net/guides/aquarium-floor-load-and-stand-weight)
- **Planted tank substrate bag math**: [Planted Tank Substrate Calculator Guide](https://finpado.net/guides/planted-tank-substrate-bag-calculator-guide)

## Key Insight

The common hobby rule of thumb (**"10 lb per gallon"**) understates heavy glass, stands, and rock, and hides footprint concentration: a **55-gallon tank** (`48.25" × 12.75"`) is significantly lighter than a **75-gallon tank** (`48.5" × 18.5"`), yet puts nearly identical **PSF** on the floor because it is 5.75 inches narrower.

| Tank | Outside (in) | Footprint | Empty | Mfg Filled | Footprint PSF (Tank Only) |
|---|---|---:|---:|---:|---:|
| 10 gallon | 20.25 × 10.5 × 12.5625 | 1.48 sq ft | 11 lb | 111 lb | 75.0 psf |
| 20 gallon long | 30.25 × 12.5 × 12.75 | 2.63 sq ft | 25 lb | 225 lb | 85.6 psf |
| 29 gallon | 30.25 × 12.5 × 18.75 | 2.63 sq ft | 40 lb | 330 lb | 125.5 psf |
| 40 gallon breeder | 36.1875 × 18.25 × 16.9375 | 4.59 sq ft | 58 lb | 458 lb | 99.8 psf |
| 55 gallon | 48.25 × 12.75 × 21 | 4.27 sq ft | 78 lb | 625 lb | 146.4 psf |
| 75 gallon | 48.5 × 18.5 × 21.125 | 6.23 sq ft | 98 lb | 785 lb | 126.0 psf |
| 90 gallon | 48.5 × 18.5 × 25.125 | 6.23 sq ft | 135 lb | 1050 lb | 168.5 psf |
| 125 gallon | 72.5 × 18.5 × 23.125 | 9.31 sq ft | 177 lb | 1400 lb | 150.4 psf |
| 150 gallon | 72.5 × 18.5 × 29.5 | 9.31 sq ft | 281 lb | 1800 lb | 193.3 psf |
| 210 gallon | 72.5 × 24.5 × 29.625 | 12.34 sq ft | 343 lb | 2450 lb | 198.5 psf |

> Note: Add stand weight (60–180+ lb), wet substrate, and hardscape for total structural load. US residential 30/40 psf building code live loads are **uniform** area design loads, not a simple pass/fail cap directly under a tank footprint.

## Files Included

- `data/standard_tanks_weights_psf.csv` — All 20 standard sizes with imperial, metric, footprint, and PSF columns
- `data/standard_tanks_weights_psf.json` — Same dataset in JSON with source metadata
- `calc_floor_load.py` — Zero-dependency Python script to estimate total weight + PSF with custom substrate, stand, and hardscape

## Run Quick Check

```bash
python3 calc_floor_load.py
```

## License

MIT / CC-BY-4.0 (attribution: [finpado.net](https://finpado.net/)).
