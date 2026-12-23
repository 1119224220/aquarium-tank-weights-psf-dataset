#!/usr/bin/env python3
"""Compute realistic filled aquarium weight and footprint PSF from CSV specs."""
import csv
import sys


def calc_load(length_in: float, width_in: float, gallons: float, empty_lb: float,
              substrate_in: float = 2.0, stand_lb: float = 0.0, hardscape_lb: float = 0.0):
    area_sqft = (length_in * width_in) / 144.0
    water_lb = gallons * 8.345
    # Wet silica sand ~95 lb/ft^3 (displaces ~0.35 of its volume in water; net added ~65 lb/ft^3)
    sand_cuft = area_sqft * (substrate_in / 12.0)
    net_substrate_lb = sand_cuft * 65.0
    total_lb = empty_lb + water_lb + net_substrate_lb + stand_lb + hardscape_lb
    return {
        "footprint_sqft": round(area_sqft, 2),
        "total_lb": round(total_lb, 1),
        "total_kg": round(total_lb * 0.453592, 1),
        "footprint_psf": round(total_lb / area_sqft, 1),
    }


if __name__ == "__main__":
    with open("data/standard_tanks_weights_psf.csv") as f:
        for row in csv.DictReader(f):
            if row["id"] in ("us40b", "us55", "us75", "us125"):
                out = calc_load(
                    float(row["length_in"]), float(row["width_in"]),
                    float(row["nominal_gallons"]), float(row["empty_glass_lb"]),
                    substrate_in=2.0,
                    stand_lb={"us40b": 60, "us55": 75, "us75": 100, "us125": 180}[row["id"]],
                )
                print(f"{row['name']:18s} -> {out}")
