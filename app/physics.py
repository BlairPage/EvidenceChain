"""Idealized educational RF propagation equations — not exposure or targeting."""
import math

def rf_model(frequency_mhz: float, distance_km: float) -> dict:
    if not math.isfinite(frequency_mhz) or not 0 < frequency_mhz <= 100000:
        raise ValueError("frequency_mhz must be finite and in (0, 100000]")
    if not math.isfinite(distance_km) or not 0 < distance_km <= 1000000:
        raise ValueError("distance_km must be finite and in (0, 1000000]")
    return {"frequency_mhz": frequency_mhz, "distance_km": distance_km,
            "free_space_path_loss_db": 32.44 + 20 * math.log10(frequency_mhz) + 20 * math.log10(distance_km),
            "wavelength_m": 299.792458 / frequency_mhz,
            "photon_energy_ev": 4.135667696e-9 * frequency_mhz,
            "limitations": "Idealized free-space propagation only. Not an exposure, targeting, or neurological-effects assessment."}
