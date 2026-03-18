---
name: Query PoB Database
description: Uses the pob_query.py script to extract Path of Building database information (gems, uniques, passives, mods, etc.) from Lua files into easily readable JSON formats for AI analysis.
---

# Query PoB Database Skill

This skill provides a standardized way for you (the AI) to dynamically extract and query the Path of Building (PoB) database. Since PoB stores its data in deeply nested, complex Lua tables (often containing special functions or `math.huge` values), directly reading the `.lua` files can be extremely difficult and error-prone.

Instead, you must use the `pob_query.py` script to convert the required Lua files into JSON on the fly, and then read the JSON.

## Setup & Prerequisites
- The parser script is actively located at `c:\Users\ASAHI\Desktop\Personal_Research\dylan_otherCode\PoB_testAI\pobDatabase\pob_query.py`.
- The `slpp` python package must be installed (it has already been installed).

## How to Query the Database

When the user asks you to look up information from the Path of Building database (such as the attributes of a specific Unique item, a Gem's tags and requirements, or item mod weights), follow exactly these steps:

### Step 1: Identify the Target Lua File
Determine which database file contains the target information. All paths should be referenced relative to `PathOfBuilding/src/`.
- **Gems**: `Data/Gems.lua`
- **Unique Items**: `Data/Uniques/[type].lua` (Types include: `belt.lua`, `amulet.lua`, `axe.lua`, `ring.lua`, `helmet.lua`, etc.)
- **Cluster Jewels**: `Data/ClusterJewels.lua`
- **Item Modifiers (Rares/Crafting)**: `Data/ModItem.lua`, `Data/ModFlask.lua`, `Data/ModJewel.lua`
- **Passives Tree**: `TreeData/[version]/tree.lua`

### 步驟 2：提取並篩選資料
使用 `pob_query.py` 腳本將 Lua 資料轉換為 JSON。
**為了節省 Token 並提高準確度，請務必使用篩選功能：**

```powershell
# 1. 如果只需要特定道具（例如：塑界者之觸）
python pob_query.py Data/Uniques/gloves.lua --name "Shaper's Touch" --structure

# 2. 如果要批次提取整個類別到 JSON 以供後續分析
python pob_query.py Data/Uniques/wand.lua --export temp_wands.json --structure

# 3. 提取基礎遊戲常數（例如：力量加生命、智力加護盾的比例）
python pob_query.py Data/Misc.lua --name "characterConstants" --export character_constants.json
```

*   `--name`: 僅回傳名稱符合的內容，極大減少輸出的字元數。
*   `--structure`: 將原始字串解析為結構化的 JSON 字典（包含 `name`, `base`, `raw` 欄位）。

### 步驟 3：分析 JSON 資料
如果是使用 `--export` 產生的文件，使用 `grep_search` 或 `view_file` 進行分析。如果是直接輸出的篩選結果，直接在對話中閱讀即可。

> [!TIP]
> **Token 省錢祕訣**：
> 始終優先使用 `--name` 進行精確查詢。只有在不確定全名或是需要跨道具比較時，才提取完整 JSON 文件。
After the extraction is complete (`Status: DONE`), use `grep_search` or `view_file` to search the newly created `.json` file for the specific entry (e.g. searching for `"Astramentis"` in `temp_amulet.json`).

*Tip: `grep_search` is excellent for finding the exact line number of an item, and then you can use `view_file` to read the chunk of lines around it.*

### Step 4: Output to the User
Synthesize the JSON stats back into a human-readable format and respond to the User. Provide stat breakdowns, requirements, or tags based on what the user asked.

## Usage Example

**User:** "Can you look up the stats for the unique belt 'Mageblood'?"

**AI Workflow:**
1. Call `run_command`: `python pob_query.py Data/Uniques/belt.lua --export temp_belt.json` (inside `pobDatabase`).
2. Call `grep_search`: Query `"Mageblood"` in `temp_belt.json`.
3. Call `view_file`: Read the lines surrounding the match to get the `baseType` and `modList`.
4. Output the stats to the User.
