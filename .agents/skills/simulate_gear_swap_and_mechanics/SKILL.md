---
name: Simulate Gear Swap and Evaluate Mechanics
description: Standardized workflow for simulating PoE gear swaps and evaluating complex defensive/ascendancy mechanics to reduce token usage and improve precision.
---

# Skill: Simulate Gear Swap & Evaluate Mechanics (PoE)

這個 Skill 旨在將「換裝計算」與「複雜機制評估 (如 EB+MoM, 禁忌珠寶, 血裔)」標準化。透過系統化的腳本與檢核表，避免冗長的手動推算，大幅降低 Token 消耗，並提高命中、護盾等數值預測的精準度。

## 1. 換裝模擬標準化 (Gear Swap Fast-Track)

**痛點**：過去的對話中，我們頻繁使用 `view_file` 閱讀數百行的 XML 來找尋單一裝備的數值，再手動相加減，這極度消耗 Token 且容易漏看（例如漏算局部 Base ES 或附魔）。

**優化動作**：
未來執行任何換裝預測時，必須嚴格遵守以下腳本化流程：
1. **直接讀取最終狀態**：使用 Python 腳本先從 `<PlayerStat>` 抓取 `Curr_Str`, `Curr_Int`, `Curr_ES`, `Curr_Mana` 等最終數值作為 Baseline。
2. **隔離目標裝備**：撰寫腳本直接定位要脫下的 `<Item id="X">`，自動提取其提供的基礎點數 (Flat) 與百分比 (%)。
3. **公式化代入**：將「脫下裝備的損失」與「穿上新裝備的增益」代入統一公式。
    * *絕對不可忘記*：某些傳奇（如塑界者之觸）的轉換率會帶來 Base 與 % 的雙重變動。

## 2. 核心防禦與消耗機制檢核表 (Mechanics Checklist)

當玩家提及特定流派機制時，AI 必須**立刻觸發**對應的 XML 數據檢核，而不是憑空推測：

### A. 當玩家提及 EB (異能魔力) + MoM (心靈昇華)
*   [ ] **檢核 `<PlayerStat stat="ManaUnreserved">`**：確認未保留魔力。如果保留近 100%，MoM 只能靠 ES 扛。
*   [ ] **檢核 `<PlayerStat stat="ChaosResist">`**：**極致關鍵！** 混沌傷害穿透 ES，直接打在魔力/生命上。若混抗過低（如 11%），必須強烈警告玩家補滿。
*   [ ] **檢核「消耗機制」**：確認玩家的技能/武器是否依賴「高消耗」來疊加 Buff（如靛藍之冠、特定突變詞綴）。

### B. 當玩家提及「對對碰 / 禁忌珠寶 (Forbidden Jewels)」
*   [ ] 回顧玩家的職業池。例如判官 (Templar) 只能選聖宗或守護者。
*   [ ] **聖宗 (思緒聖所)**：會給予海量 ES，但會 **「減少 50% 技能消耗」**。若玩家流派依賴高消耗，必須立刻將此視為「陷阱機制」並阻止玩家。
*   [ ] **守護者 (信念之輝)**：基於被保留的魔力給予 ES。計算時必須抓取 `Mana - ManaUnreserved` 來計算精確收益。

### C. 當玩家提及「血裔 (Bloodlines) / 迷霧之王 / +1 戒指」
*   [ ] **識別 3.27 機制**：確認玩家指的是「無名血裔 (Nameless Bloodline)」的「未見之手 (Unseen Hand)」。
*   [ ] **代價評估 (極其重要)**：該血裔的代價是「強制禁用一個裝備槽 (項鍊、腰帶或藥劑)」。
*   [ ] **比對核心裝備**：掃描玩家當前的項鍊或腰帶（如狼王項鍊、獵首等）。若該部位提供超過 30% 流派強度，必須果斷建議玩家放棄 +1 戒指。

## 3. 執行原則
*   **不盲目讀檔**：除非需要確認技能串法，否則絕對不要用 `view_file` 大範圍滾動 XML。請善用 `grep_search` 搭配正則表達式快速提取 `<PlayerStat stat="X" value="Y"/>`。
*   **精準回覆**：直接給出「舊數值 -> 新數值 (差距)」的對照表，跳過冗長的計算推衍過程。
