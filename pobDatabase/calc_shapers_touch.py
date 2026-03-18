import xml.etree.ElementTree as ET

def evaluate_shapers_touch(xml_path):
    tree = ET.parse(xml_path)
    root = tree.getroot()
    
    stats = {}
    for stat in root.findall(".//PlayerStat"):
        stats[stat.get("stat")] = float(stat.get("value"))
    
    # 1. Base State (from XML)
    curr_str = stats.get("Str", 2490.0)
    curr_int = stats.get("Int", 496.0)
    curr_dex = stats.get("Dex", 117.0)
    curr_mana = stats.get("Mana", 909.0)
    curr_es = stats.get("EnergyShield", 797.0)
    curr_life = stats.get("Life", 6392.0)
    curr_mana_inc = stats.get("Spec:ManaInc", 0.0)
    curr_es_inc = stats.get("Spec:EnergyShieldInc", 12.0) / 100.0  # from passives mostly
    curr_life_inc = stats.get("Spec:LifeInc", 98.0) / 100.0
    
    # --- Assumptions based on previous Amulet swap + Shaper's Touch swap ---
    # We will compute the NEW attribute values first.
    # Current Amulet has 34% inc Attributes. New has 32% inc + 10% str/int. Net = +8% str/int inc.
    # We estimate Base Str = curr_str / 2.0 (assuming ~100% total inc str).
    # Since we are removing Sorrow Clutches, we lose 54 Base Str.
    # Let's say:
    total_str_inc = 1.0  
    base_str = curr_str / (1 + total_str_inc)
    
    new_base_str = base_str - 54.0
    new_total_str_inc = total_str_inc + 0.08
    new_str = new_base_str * (1 + new_total_str_inc)
    
    # Int logic (assuming ~70% total inc currently)
    total_int_inc = 0.70
    base_int = curr_int / (1 + total_int_inc)
    new_total_int_inc = total_int_inc + 0.08
    new_int = base_int * (1 + new_total_int_inc)
    
    new_dex = curr_dex # unchanged
    
    # 2. ES Calculation
    # Sorrow Clutches gave 226 Base ES (local).
    # Shaper's Touch gives ~130 Base ES (local).
    base_es_loss = 226.0 - 130.0
    
    # Current global ES scale: curr_es_inc + Int/5 (every 5 int = 1% es)
    # Wait, XML says Spec:EnergyShieldInc=12. Int gives 1% per 5.
    curr_global_es_inc = curr_es_inc + (curr_int // 5) / 100.0
    # Also some other sources might exist. Let's estimate true base ES:
    true_base_es = curr_es / (1 + curr_global_es_inc)
    new_base_es = true_base_es - base_es_loss
    
    # Shaper's Touch adds 1% ES per 10 Str globally.
    new_global_es_inc = curr_es_inc + (new_int // 5) / 100.0 + (new_str // 10) / 100.0
    new_es = new_base_es * (1 + new_global_es_inc)
    
    # 3. Mana Calculation
    # Shaper's Touch gives +1 Mana per 4 Str.
    # Base Mana from Str:
    base_mana_gain = new_str // 4
    # Int gives 1 mana per 2 Int.
    mana_from_int_diff = (new_int // 2) - (curr_int // 2)
    
    true_base_mana = curr_mana / (1 + curr_mana_inc)
    new_base_mana = true_base_mana + base_mana_gain + mana_from_int_diff
    new_mana = new_base_mana * (1 + curr_mana_inc)
    
    # 4. Life Calculation
    # DEX to Life: 1 life per 4 dex = ~29 life base
    # Lose 107 base life from Sorrow Clutches
    loss_base_life = 107.0 - (new_dex // 4)
    # Str diff to life: +1 base life per 2 Str
    str_life_diff = (new_str // 2) - (curr_str // 2)
    
    true_base_life = curr_life / (1 + curr_life_inc)
    new_base_life = true_base_life - loss_base_life + str_life_diff
    new_life = new_base_life * (1 + curr_life_inc)
    
    print("--- MoM Eval ---")
    print(f"Str: {new_str:.0f}  Int: {new_int:.0f}")
    print(f"ES: {curr_es:.0f} -> {new_es:.0f} (+{new_es - curr_es:.0f})")
    print(f"Mana: {curr_mana:.0f} -> {new_mana:.0f} (+{new_mana - curr_mana:.0f})")
    print(f"Life: {curr_life:.0f} -> {new_life:.0f} ({new_life - curr_life:+.0f})")
    print(f"MoM Info: You have req unreserved mana?")

if __name__ == "__main__":
    calculate_xml = r"c:\Users\ASAHI\Desktop\Personal_Research\dylan_otherCode\PoB_testAI\Charactor_Pob\daddy_smash_decoded.xml"
    evaluate_shapers_touch(calculate_xml)
