"""
Project: CHALAN-AGRI-SHIELD | Contributors: Istiak Abir & Nusrat Jahan Orin (ICE, BAUET)
"""
from modules.hydro_satellite_ai import AdvancedAgriHydroEngine
from modules.lorawan_microgrid import RuralTelecomMicrogrid

if __name__ == "__main__":
    agri = AdvancedAgriHydroEngine()
    net = RuralTelecomMicrogrid()
    print("FAO-56:", agri.compute_fao56_irrigation(33.5, 58, 2.4, 26.0, (38, 24, 30)))
    print("MUSKINGUM:", agri.muskingum_flood_routing(1420, 1150, 13.15))
    print("SATELLITE:", agri.multispectral_crop_stress(0.76, 0.16, 0.28))
    print("LORAWAN:", net.evaluate_lorawan_link(14.2))
    print("MICROGRID:", net.balance_solar_microgrid(4.8, 3.5, 78))
