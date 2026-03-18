import xml.etree.ElementTree as ET

def find_item_by_id(root, item_id):
    for item in root.findall(".//Item"):
        if item.get("id") == item_id:
            return item.text
    return None

def get_flat_stats(item_text):
    stats = {"str": 0, "int": 0, "dex": 0, "life": 0, "es": 0, "mana": 0}
    if not item_text: return stats
    for line in item_text.split("\n"):
        line = line.strip()
        if "+" in line and "to Strength" in line: stats["str"] += int(line.split("+")[1].split()[0])
        if "+" in line and "to Intelligence" in line: stats["int"] += int(line.split("+")[1].split()[0])
        if "+" in line and "to maximum Life" in line: stats["life"] += int(line.split("+")[1].split()[0])
        if "Energy Shield:" in line: stats["es"] = int(line.split(":")[1].strip())
    return stats

def run_precise_eval(xml_path):
    tree = ET.parse(xml_path)
    root = tree.getroot()
    
    stats = {stat.get("stat"): float(stat.get("value")) for stat in root.findall(".//PlayerStat")}
    
    # 1. Current State
    curr_str = stats["Str"]
    curr_int = stats["Int"]
    curr_mana = stats["Mana"]
    curr_es = stats["EnergyShield"]
    
    # 2. Get current glove stats (Item 6)
    glove_text = find_item_by_id(root, "6")
    glove_stats = get_flat_stats(glove_text)
    
    # 3. Estimate Total % Increasess (Backtrack)
    # Iron Fortress: 1% per 15 Str. 2490 / 15 = 166%
    # Amulet: 34%
    # Tree/Others: Let's assume another 50%
    # Total inc Str approx 2.5 (250%). multiplier = 3.5
    total_inc_str_mult = 3.5 
    base_str = curr_str / total_inc_str_mult
    
    # New Stats with Shaper's Touch and New Amulet
    # Amulet change: 34% -> 42% (Gain 8%)
    # New Multiplier = 3.5 - 0.34 + 0.42 = 3.58
    # Str: Lose 54 base from gloves
    new_str = (base_str - 54) * 3.58
    
    # Int: 496. Assume 1.8x mult.
    base_int = 496 / 1.8
    new_int = base_int * 1.88 # 1.8 - 0.34 + 0.42
    
    # Mana Calculation
    # Shaper's Touch: +1 Mana per 4 Str.
    # Current Mana mult = 1.0 (Spec:ManaInc = 0)
    # Int gives 1 mana per 2 Int.
    # Current base mana from Int = 496 / 2 = 248.
    # New base mana from Int = new_int / 2 = 259.
    # New base mana from Str = new_str / 4 = 619.
    # Remaining base mana = 909 - 248 = 661.
    new_mana = 661 + 259 + 619
    
    # ES Calculation
    # Sorrow Clutches: 226 local ES.
    # Shaper's Touch: 130 local ES.
    # Current ES mult = 1.0 (Spec) + 0.12 (Passives) + (496 // 5) / 100 = 2.11
    # Base ES (global) = 797 / 2.11 = 377.
    # Base ES change = 377 - (226 - 130) = 281.
    # New ES Mult = 1.12 + (new_int // 5) / 100 + (new_str // 10) / 100
    # New ES Mult = 1.12 + 1.03 + 2.47 = 4.62
    new_es = 281 * 4.62
    
    print(f"NEW_STR: {new_str:.0f}")
    print(f"NEW_INT: {new_int:.0f}")
    print(f"NEW_MANA: {new_mana:.0f}")
    print(f"NEW_ES: {new_es:.0f}")

if __name__ == "__main__":
    run_precise_eval(r"c:\Users\ASAHI\Desktop\Personal_Research\dylan_otherCode\PoB_testAI\Charactor_Pob\daddy_smash_decoded.xml")
