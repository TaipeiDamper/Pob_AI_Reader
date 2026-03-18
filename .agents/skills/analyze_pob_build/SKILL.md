# Skill: Analyze PoB Build

這個 Skill 讓 AI 正確地解碼、提取並分析 Path of Building (PoB) 的角色 Build 代碼或 pobb.in 連結。

## 核心工具
- **腳本路徑**: `c:\Users\ASAHI\Desktop\Personal_Research\dylan_otherCode\PoB_testAI\pobDatabase\decode_pob.py`
- **依賴項**: `requests` (用於從 pobb.in 抓取原始代碼)

## 練習工作流

### 步驟 1：取得並解碼 Build
如果您收到一個 pobb.in 連結或一串 Base64 代碼，請執行解碼腳本：

```powershell
# 使用 URL 查詢 (自動抓取 raw 資料)
python decode_pob.py "https://pobb.in/xxxxxx" --output "my_build.xml"

# 使用原始代碼字串
python decode_pob.py "eNrt..." --output "my_build.xml"

# 使用存放代碼的 md/txt 檔案
python decode_pob.py "Charactor_Pob\daddy_smash.md" --output "daddy.xml"
```

### 步驟 2：提取核心數據 (XML 分析)
解碼後的 XML 包含角色所有詳細資訊。請使用 `view_file` 閱讀前 100 行，重點關注 `<PlayerStat>` 標籤：

```xml
<PlayerStat stat="Str" value="2490"/>
<PlayerStat stat="TotalDPS" value="445020763.22131"/>
<PlayerStat stat="Life" value="6392"/>
```

- **常用屬性**: `Str`, `Dex`, `Int`, `Life`, `EnergyShield`, `TotalDPS`, `MainHandAccuracy`
- **Config 檢查**: 搜尋 `<Config>` 標籤確認戰鬥設定（如是否勾選對抗 Boss、藥水等）。

### 步驟 3：結合資料庫進行深入分析
如果 XML 中提到某件特殊傳奇裝備（如 `Shaper's Touch`）或技能，請結合 `Query PoB Database` (即另一個 SKILL) 來核對該裝備的原始縮放公式。

## 技巧
- **快速概覽**: 執行 `decode_pob.py` 時，如果解碼成功，會直接在終端輸出 XML 檔案路徑。
- **配置一致性**: 如果發現 PoB 計算與預期不符，優先查看 XML 中的 `<Config>` 段落。
