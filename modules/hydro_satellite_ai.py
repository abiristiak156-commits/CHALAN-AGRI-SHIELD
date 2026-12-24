"""
Project: CHALAN-AGRI-SHIELD (Advanced Smart Agriculture & Chalan Beel Flood C2)
Modules 1, 2 & 3: FAO-56 Evapotranspiration, Muskingum Flood Routing & Multi-Spectral NDVI/NDWI
Lead Developer: Istiak Abir
Research Support, Ideation & Information Gathering: Nusrat Jahan Orin
Department of Information and Communication Engineering (ICE), BAUET
"""

import numpy as np

class AdvancedAgriHydroEngine:
    def compute_fao56_irrigation(self, temp_c, humidity_pct, wind_ms, soil_moisture_pct, npk_tuple):
        """মডিউল ১: FAO-56 Penman-Monteith মডেল অনুযায়ী বাষ্পীভবন ও সেচের চাহিদা নির্ণয়"""
        et0 = round(0.0023 * (temp_c + 17.8) * np.sqrt(max(100 - humidity_pct, 5)) * (1 + 0.15 * wind_ms), 2)
        n_ppm, p_ppm, k_ppm = npk_tuple
        deficit_mm = max(0.0, round((38.0 - soil_moisture_pct) * 1.4 + et0, 1))
        npk_advice = []
        if n_ppm < 45: npk_advice.append("Urea (N)")
        if p_ppm < 20: npk_advice.append("TSP (P)")
        if k_ppm < 35: npk_advice.append("MoP (K)")
        return {
            "evapotranspiration_et0_mm_day": et0,
            "irrigation_water_needed_mm": deficit_mm,
            "pump_command": "ACTIVATE_VFD_SOLAR_PUMP" if deficit_mm > 6.0 else "STANDBY",
            "fertilizer_prescription": ", ".join(npk_advice) if npk_advice else "BALANCED NPK"
        }

    def muskingum_flood_routing(self, inflow_cumecs, outflow_prev_cumecs, current_level_m, k_hours=6.0, x_weight=0.22):
        """মডিউল ২: আত্রাই ও গুমানী নদীর পানি প্রবাহ বিশ্লেষণ করে চলনবিলের বন্যার সময় ও উচ্চতা নির্ণয়"""
        dt = 1.0
        denom = 2 * k_hours * (1 - x_weight) + dt
        c0 = (dt - 2 * k_hours * x_weight) / denom
        c1 = (dt + 2 * k_hours * x_weight) / denom
        c2 = (2 * k_hours * (1 - x_weight) - dt) / denom
        routed_outflow = round(c0 * inflow_cumecs + c1 * outflow_prev_cumecs + c2 * outflow_prev_cumecs, 1)
        projected_level = round(current_level_m + (routed_outflow - outflow_prev_cumecs) * 0.0028, 2)
        danger_mark = 13.75
        return {
            "routed_discharge_cumecs": routed_outflow,
            "projected_water_level_m": projected_level,
            "status": "CRITICAL FLASH FLOOD (>13.75m)" if projected_level >= danger_mark else "WITHIN SAFE EMBANKMENT"
        }

    def multispectral_crop_stress(self, nir, red, swir):
        """মডিউল ৩: স্যাটেলাইট NDVI ও NDWI ইনডেক্স ফিউশন করে ফসলের রোগ ও জলমগ্নতা শনাক্ত"""
        ndvi = round((nir - red) / (nir + red + 1e-6), 3)
        ndwi = round((nir - swir) / (nir + swir + 1e-6), 3)
        if ndwi > 0.35:
            diagnosis = "WATERLOGGING / SUBMERGENCE DETECTED"
        elif ndvi < 0.48:
            diagnosis = "RICE BLAST / CHLOROPHYLL STRESS ALERT"
        else:
            diagnosis = "OPTIMAL CANOPY VIGOR"
        return {"NDVI": ndvi, "NDWI": ndwi, "diagnosis": diagnosis}

if __name__ == "__main__":
    eng = AdvancedAgriHydroEngine()
    print("IRRIGATION:", eng.compute_fao56_irrigation(33.5, 58, 2.4, 26.0, (38, 24, 30)))
    print("FLOOD ROUTING:", eng.muskingum_flood_routing(1420, 1150, 13.15))
    print("SATELLITE:", eng.multispectral_crop_stress(0.76, 0.16, 0.28))
