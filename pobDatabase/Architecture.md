# Path of Building 資料庫拆解與分析架構

這個目錄（`pobDatabase`）包含了為未來 AI 分析或查詢而設計的 Path of Building (PoB) 資源提取架構。
因為 Path of Building 大量依賴原生的 Lua 資料表（Tables）作為資料庫來儲存遊戲物品、天賦樹與技能寶石，直接讓 AI 閱讀未處理的 Lua 腳本會耗費大量 token 並且容易出錯。

為了使 AI 能夠簡單輕鬆地查資料並討論 build，我設計了以下的架構：

## 1. 資料庫位置映射表 (Data Locations)
如果你想要查詢特定種類的資訊，可以對應到 PoB 的原始資料夾中（位於 `../PathOfBuilding/src/Data`）：

- **技能寶石 (Gems)**: `Data/Gems.lua` - 所有技能寶石的標籤（Tags）、屬性要求與名稱。
- **獨特物品 (Uniques)**: `Data/Uniques/` 目錄下的多個 lua 檔（例如 `ring.lua`, `amulet.lua` 等），這裡存放所有綁定詞綴。
- **星團珠寶 (Cluster Jewels)**: `Data/ClusterJewels.lua`。
- **天賦樹 (Passive Tree)**: `TreeData/` (根據版本，比如 `TreeData/3_24/tree.lua`)。裡面通常有天賦節點、座標、屬性加成。
- **詞綴庫 (Modifiers)**: `Data/ModItem.lua`, `Data/ModFlask.lua` 等存放了遊戲中各種可能的隨機詞綴及其權重（Weight）。

## 2. 自動提取工具 (`pob_query.py`)
為了解決 Lua 到 AI 分析的障礙，我已經為您撰寫了一個名為 `pob_query.py` 的 Python 工具。此工具使用 `slpp` 核心，自動將複雜的 Lua 資料庫檔案轉換成 Python 的 Dictionary / JSON 格式。

### 如何讓 AI 幫你查資料 (AI 查詢指令)
你可以直接在指示中要求 AI：「請幫我看看 fireball 的技能標籤」，此時作為 AI，我會自己去使用以下指令來查詢資料：

```bash
# 讓 AI 在背景將指定的 Lua 資料庫檔案匯出為 JSON
python pob_query.py Data/Gems.lua --export gems_export.json
```

執行後，`pobDatabase` 內會生成相對應的 `.json` 檔案。AI 就能用 `cat` 搭配 `grep` 或是直接解析 JSON 結構，瞬間為你提供準確的回覆。

## 3. 日常應用範例

### 範例：查詢某件傳奇物品
使用者要求：「請用工具查一下 Headhunter 的屬性」
AI 操作：
1. `python pob_query.py Data/Uniques/belt.lua --export output.json`
2. 讀取 `output.json` 並尋找 `"Headhunter"`，將上面的詞綴回報給使用者。

### 範例：分析 Build / 構建
對於分析 Build 的 `.xml` 存檔，您只要將 Build 的 XML（或 POB Code 匯出）放到 `pobDatabase` 或對話中。AI 可以讀取該 XML 的內容，並依照 `pob_query` 自動對照物品與技能寶石，完成完整的 Build 健檢！

## 系統需求
- 本目錄已經預裝了所需要的 `slpp` python 套件。
- 只要 AI 能執行 Python（背景指令），這套架構就能 100% 運作。
