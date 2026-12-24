"""
Project: CHALAN-AGRI-SHIELD | Modules 4, 5 & 6: LoRaWAN Telemetry, Solar Microgrid & Farmer Alert
Authors: Istiak Abir & Nusrat Jahan Orin (Department of ICE, BAUET)
"""
import numpy as np

class RuralTelecomMicrogrid:
    def evaluate_lorawan_link(self, dist_km=14.2, sf=11, tx_power_dbm=20):
        """মডিউল ৪: চলনবিলের ভেতরের সেন্সর থেকে গেটওয়ে পর্যন্ত 915 MHz LoRaWAN লিংক বাজেট"""
        path_loss = round(92.45 + 20 * np.log10(0.915) + 27 * np.log10(dist_km), 1)
        rssi = round(tx_power_dbm - path_loss, 1)
        sensitivity = -134.5 if sf == 11 else -129.0
        snr = round(rssi - sensitivity, 1)
        return {"rssi_dbm": rssi, "link_margin_db": snr, "status": "LINK ROBUST" if snr > 5 else "WEAK"}

    def balance_solar_microgrid(self, solar_kw, pump_load_kw, battery_soc_pct):
        """মডিউল ৫: সোলার প্যানেল ও ব্যাটারি ব্যাকআপ সমন্বয় করে স্মার্ট সেচ পাম্প পরিচালনা"""
        if solar_kw >= pump_load_kw or battery_soc_pct > 40:
            return {"power_source": "SOLAR_DIRECT" if solar_kw >= pump_load_kw else "HYBRID_BATTERY", "grid_export_kw": max(0.0, round(solar_kw - pump_load_kw, 2))}
        return {"power_source": "LOW_BATTERY_THROTTLE", "grid_export_kw": 0.0}
