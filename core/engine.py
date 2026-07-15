
from math import exp

def _clamp(x, lo, hi): return max(lo, min(hi, x))

def analyze_process(waste_tpd, plastic_quality, temperature, steam_ratio, oxygen_ratio, renewable_share):
    # Transparent surrogate model for an academic prototype; not a validated reactor model.
    temp_fit = exp(-((temperature - 850) / 190) ** 2)
    steam_fit = exp(-((steam_ratio - 0.8) / 0.55) ** 2)
    oxygen_fit = exp(-((oxygen_ratio - 0.35) / 0.22) ** 2)
    quality = plastic_quality / 100
    process_factor = 0.38*temp_fit + 0.24*steam_fit + 0.20*oxygen_fit + 0.18*quality
    syngas_index = 100 * _clamp(process_factor, 0, 1)
    energy_mwh_day = waste_tpd * (0.16 + 0.28*process_factor)
    climate_index = 100 - (0.55*renewable_share + 20*process_factor)
    climate_index = _clamp(climate_index, 5, 100)

    penalties = 0
    recommendations = []
    if temperature < 780:
        penalties += 10; recommendations.append("Review reactor temperature: the simulated model indicates reduced conversion performance at the current setting.")
    elif temperature > 1000:
        penalties += 8; recommendations.append("Review excessive temperature: higher thermal demand may reduce overall sustainability performance.")
    if steam_ratio < 0.45 or steam_ratio > 1.35:
        penalties += 7; recommendations.append("Move the steam-to-feed ratio toward the model's stable operating region and validate experimentally.")
    if oxygen_ratio < 0.22 or oxygen_ratio > 0.55:
        penalties += 7; recommendations.append("Review oxygen-to-feed ratio; the simulated configuration is outside the preferred model region.")
    if renewable_share < 30:
        recommendations.append("Increase renewable electricity contribution where feasible to reduce the estimated climate-impact index.")
    if plastic_quality < 50:
        recommendations.append("Improve feedstock preprocessing and characterization to reduce variability.")
    if not recommendations:
        recommendations.append("The simulated parameters are within the model's preferred region; continue monitoring and validate against real experimental data.")

    score = _clamp(45 + 45*process_factor + 0.10*renewable_share - penalties, 0, 100)
    status = "Optimal" if score >= 85 else "Stable" if score >= 70 else "Attention Required" if score >= 50 else "High Risk"
    return {
        "waste_tpd": waste_tpd, "syngas_index": syngas_index, "energy_mwh_day": energy_mwh_day,
        "climate_index": climate_index, "score": score, "status": status,
        "recommendations": recommendations
    }

def compare_scenarios(a, b):
    ra, rb = analyze_process(**a), analyze_process(**b)
    # Higher score and lower climate index are preferred.
    va = ra["score"] - 0.15*ra["climate_index"]
    vb = rb["score"] - 0.15*rb["climate_index"]
    return ra, rb, "A" if va >= vb else "B"
