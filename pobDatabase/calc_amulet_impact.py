import xml.etree.ElementTree as ET
import math

def calculate_improvement(xml_path):
    tree = ET.parse(xml_path)
    root = tree.getroot()
    
    # Current stats from PlayerStat tags
    stats = {}
    for stat in root.findall(".//PlayerStat"):
        stats[stat.get("stat")] = float(stat.get("value"))
    
    curr_str = stats.get("Str", 2490.0)
    curr_int = stats.get("Int", 496.0)
    curr_dps = stats.get("TotalDPS", 445020763.0)
    curr_life = stats.get("Life", 6392.0)
    curr_es = stats.get("EnergyShield", 797.0)
    
    # Estimate Base Attributes and Total % Inc
    # We know the amulet gives 34% increased Attributes.
    # TotalStr = BaseStr * (1 + TotalStrInc)
    # TotalStrInc = AmuletInc + OtherInc
    # For high-end builds, TotalStrInc is usually around 90-110%.
    # Let's assume 100% total increase for now as a baseline.
    total_str_inc = 1.0  # 100% total
    base_str = curr_str / (1 + total_str_inc)
    
    # New Amulet: -34% Attributes, +32% Attributes, +10% Str, +10% Int
    # Net Str Change: -34 + 32 + 10 = +8%
    # Net Int Change: -34 + 32 + 10 = +8%
    
    new_total_str_inc = total_str_inc + 0.08
    new_str = base_str * (1 + new_total_str_inc)
    
    new_total_int_inc = 0.7 + 0.08 # Assumed 70% total int inc
    base_int = curr_int / 1.7
    new_int = base_int * (1 + new_total_int_inc)
    
    # DPS scaling
    # Assuming primary scaling is Strength's Melee Damage (Iron Fortress)
    # Iron Fortress: 3% Inc per 10 Str
    curr_if_inc = (curr_str / 10) * 3 / 100
    new_if_inc = (new_str / 10) * 3 / 100
    
    # Total Inc Damage usually around 1500%
    curr_total_inc = 15.0
    new_total_inc = curr_total_inc + (new_if_inc - curr_if_inc)
    
    dps_multiplier = (1 + new_total_inc) / (1 + curr_total_inc)
    new_dps = curr_dps * dps_multiplier
    
    # Life scaling (Strength gives 0.5 life per 1 str)
    str_life_gain = (new_str - curr_str) * 0.5
    # Apply life increase percentage (98% in build)
    total_life_gain = str_life_gain * (1 + 0.98)
    new_life = curr_life + total_life_gain
    
    # ES Scaling (Shaper's Touch: 1% per 5 Str)
    curr_st_es_inc = (curr_str / 5) / 100
    new_st_es_inc = (new_str / 5) / 100
    
    # ES increases usually around 200% (0.12 in build? wait, PlayerStat says 12%)
    # Actually PlayerStat spec:EnergyShieldInc is 12%. 
    # Total ES % = 0.12 + Shaper's Touch
    curr_total_es_inc = 0.12 + curr_st_es_inc
    new_total_es_inc = 0.12 + new_st_es_inc
    
    # Base ES estimate
    base_es = curr_es / (1 + curr_total_es_inc)
    new_es = base_es * (1 + new_total_es_inc)

    print(f"--- Comparison Report ---")
    print(f"Strength (Str): {curr_str:.0f} -> {new_str:.0f} (+{new_str-curr_str:.0f})")
    print(f"Intelligence (Int): {curr_int:.0f} -> {new_int:.0f} (+{new_int-curr_int:.0f})")
    print(f"Life: {curr_life:.0f} -> {new_life:.0f} (+{new_life-curr_life:.0f})")
    print(f"Energy Shield: {curr_es:.0f} -> {new_es:.0f} (+{new_es-curr_es:.0f})")
    print(f"Total DPS: {curr_dps/1e6:.1f}M -> {new_dps/1e6:.1f}M (+{(new_dps-curr_dps)/1e6:.2f}M)")
    print(f"DPS Improvement: {((new_dps/curr_dps)-1)*100:.2f}%")

if __name__ == "__main__":
    calculate_improvement(r"c:\Users\ASAHI\Desktop\Personal_Research\dylan_otherCode\PoB_testAI\Charactor_Pob\daddy_smash_decoded.xml")
