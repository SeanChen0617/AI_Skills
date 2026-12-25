# Godot 4・2.5D RPG 地圖開發

分類｜遊戲開發
用途｜從 JSON 設計地形、迷宮與任務，檢查機關通行性並驗收 Godot 4 畫面。

## 使用前準備

設計時提供地圖規格或 JSON。執行測試需準備對應專案、Python 及 Godot 4。實際生成時依 [SKILL.md](SKILL.md) 分工確認所需外掛。MM_Khmer 的路徑與測試只適用於該專案。

## 跨工具使用

核心指令完整收錄在 SKILL.md，可單檔使用。技能本身不含外掛、遊戲素材或執行環境。

|環境|使用方式|
|---|---|
|Codex|將整個 godot-25d-rpg 目錄放進專案的 .agents/skills/，可在提示中指定 `$godot-25d-rpg`。MM_Khmer 已採用此路徑。|
|Claude Code|將目錄複製到專案的 .claude/skills/，開啟專案後可試用 `/godot-25d-rpg`。|
|GitHub Copilot|支援 Agent Skills 的版本可將目錄放在 .github/skills/。若已能讀取 .agents/skills/，只保留一份。|
|Cursor、Gemini、ChatGPT 或其他 AI|讓工具讀取專案中的 SKILL.md，或上傳該檔及必要的專案資料。若不支援附件，貼入全文。|

使用專案規則檔時，可將以下一句加入現有指引。依實際位置調整路徑，請勿覆蓋原有指引。

> 處理 Godot 2.5D RPG 地圖任務時，先讀取 .agents/skills/godot-25d-rpg/SKILL.md，依其中的工具分工、驗收清單與交接格式執行。

## 可直接貼給 AI 的任務

> 請套用 godot-25d-rpg 技能，先唯讀檢查 CH1-A 的三個入口、兩道閘門與東路條件。列出實際執行的測試、失敗座標與未驗證項目。不要修改檔案。

> 請依照附上的 SKILL.md 規劃一張 96×96 海港地圖。保留既有出生點及渡口，設計兩條攻略路線和可切換的水位。先交付區域配置、門狀態表和驗收案例，暫不生成地圖。

切換工具時連同上一次的交接紀錄、地圖 JSON、必要生成器與測試檔一併提供。各工具的檔案讀寫、命令執行及自動發現能力依版本與權限而異。

## 來源與限制

源自 [MM_Khmer 的技能版本 3244287](https://github.com/SeanChen0617/MM_Khmer/tree/3244287/.agents/skills/godot-25d-rpg)。預期交付地圖設計、實作或驗證報告，依任務範圍決定。缺少 Godot 顯示環境時，畫面檢查仍需另行完成。
