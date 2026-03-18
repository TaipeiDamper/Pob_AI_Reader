import urllib.request
import json
import os

# 翻譯檔案的來源 (Awakened PoE Trade 提供的 zh-TW 翻譯數據)
TRANSLATION_SOURCES = {
    "items": "https://raw.githubusercontent.com/SnosMe/awakened-poe-trade-i18n/master/zh-TW/items.json",
    "stats": "https://raw.githubusercontent.com/SnosMe/awakened-poe-trade-i18n/master/zh-TW/stats.json"
}

OUTPUT_DIR = r"c:\Users\ASAHI\Desktop\Personal_Research\dylan_otherCode\PoB_testAI\pobDatabase\Translations"

def fetch_translations():
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
        
    for name, url in TRANSLATION_SOURCES.items():
        print(f"正在從 {url} 下載 {name} 翻譯...")
        try:
            with urllib.request.urlopen(url) as response:
                data = json.loads(response.read().decode())
                output_file = os.path.join(OUTPUT_DIR, f"{name}_tw.json")
                with open(output_file, 'w', encoding='utf-8') as f:
                    json.dump(data, f, indent=4, ensure_ascii=False)
                print(f"成功保存到 {output_file}")
        except Exception as e:
            print(f"下載 {name} 失敗: {e}")

if __name__ == "__main__":
    fetch_translations()
