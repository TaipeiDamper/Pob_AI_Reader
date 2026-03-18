import os
import re
import json
from slpp import slpp

POB_SRC_PATH = r"c:\Users\ASAHI\Desktop\Personal_Research\dylan_otherCode\PoB_testAI\PathOfBuilding\src"

def clean_lua_data_string(lua_code):
    """
    Strips 'return ' or comments that might break SLPP.
    Also strips out functions inside tables which SLPP cannot parse.
    """
    # Remove -- style comments
    lua_code = re.sub(r'--.*?(\n|$)', r'\n', lua_code)
    
    # Remove return at the start
    lua_code = re.sub(r'^\s*return\s*', '', lua_code, flags=re.MULTILINE)
    
    # Remove math.huge
    lua_code = lua_code.replace("math.huge", "999999")
    
    # Simple regex to strip functions in table values like: `func = function(...) ... end,`
    # This is a bit naive but works for simple stat functions often found in PoB data.
    lua_code = re.sub(r'function\s*\([^\)]*\).*?end', '"__function__"', lua_code, flags=re.DOTALL)
    
    return lua_code

def load_lua_table_as_dict(relative_path):
    """
    Loads a pure Lua table (like Data/Gems.lua) and converts it to a Python dict.
    """
    file_path = os.path.join(POB_SRC_PATH, relative_path)
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Missing file: {file_path}")
        
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
        
    cleaned_code = clean_lua_data_string(content)
    
    try:
        return slpp.decode(cleaned_code)
    except Exception as e:
        print(f"Error decoding {file_path}. Some advanced Lua syntax might not be supported by slpp.")
        raise e

def parse_unique_string(unique_str):
    """
    Parses a PoB unique item string (raw multiline format) into a dictionary.
    Format is typically:
    Item Name
    Base Type
    [Optional: Stats/Variants]
    """
    lines = [l.strip() for l in unique_str.strip().split('\n') if l.strip()]
    if not lines:
        return None
    
    item_data = {
        "name": lines[0],
        "base": lines[1] if len(lines) > 1 else "Unknown",
        "raw": unique_str.strip()
    }
    return item_data

def export_to_json(data, output_file):
    """
    Exports dictionary data to JSON.
    """
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
    print(f"Exported data to {output_file}")

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Query and extract PoB Database files.")
    parser.add_argument("file", help="Path relative to PoB/src, e.g., 'Data/Gems.lua'")
    parser.add_argument("--export", help="Output JSON filename", default="")
    parser.add_argument("--name", help="Filter by item name (case-insensitive)", default="")
    parser.add_argument("--structure", help="Try to parse raw unique strings into dicts", action="store_true")

    args = parser.parse_args()
    
    data = load_lua_table_as_dict(args.file)
    
    # Post-processing for unique items (lists of strings)
    if isinstance(data, list) and args.structure:
        structured_data = []
        for item in data:
            if isinstance(item, str):
                p = parse_unique_string(item)
                if p:
                    structured_data.append(p)
            else:
                structured_data.append(item)
        data = structured_data

    # Filtering
    if args.name:
        name_lower = args.name.lower()
        if isinstance(data, list):
            # If it's a list, filter by name key or raw content
            filtered_data = []
            for item in data:
                if isinstance(item, dict) and "name" in item:
                    if name_lower in item["name"].lower():
                        filtered_data.append(item)
                elif isinstance(item, str) and name_lower in item.lower():
                    filtered_data.append(item)
            data = filtered_data
        elif isinstance(data, dict):
            # If it's a dict, filter by keys or nested 'name' field
            filtered_data = {}
            for k, v in data.items():
                if name_lower in k.lower():
                    filtered_data[k] = v
                elif isinstance(v, dict) and "name" in v and name_lower in v["name"].lower():
                    filtered_data[k] = v
            data = filtered_data

    if args.export:
        export_to_json(data, args.export)
    else:
        # Just print results
        if isinstance(data, (dict, list)):
            if len(data) == 1:
                print(json.dumps(data, indent=4, ensure_ascii=False))
            else:
                print(f"Loaded successfully. Found {len(data)} results.")
                if isinstance(data, list):
                    for i, item in enumerate(data[:10]):
                        name = item.get("name") if isinstance(item, dict) else item.split('\n')[0]
                        print(f" {i+1}. {name}")
                elif isinstance(data, dict):
                    print(f"Sample keys: {list(data.keys())[:5]}")
