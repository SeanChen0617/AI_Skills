# AI Skills

跨 AI 工具共用的技能庫。從目錄選擇任務，點「使用說明」查看需求和範例，或開啟 `SKILL.md` 直接交給 AI。

## 技能目錄

<!-- catalog:start -->
| 分類 | 技能 | 用途 | 文件 |
|---|---|---|---|
| 效率與成本控制 | Token 節省與預算治理 | 在 Claude Code、Codex 與 Antigravity 間統一輸入壓縮、批次並行、雙軌精簡回報與模型分級，降低 Token 消耗。 | [使用說明](skills/token-budget/README.md) · [SKILL.md](skills/token-budget/SKILL.md) |
| 遊戲開發 | Godot 4・2.5D RPG 地圖開發 | 從 JSON 設計地形、迷宮與任務，檢查機關通行性並驗收 Godot 4 畫面。 | [使用說明](skills/godot-25d-rpg/README.md) · [SKILL.md](skills/godot-25d-rpg/SKILL.md) |
<!-- catalog:end -->

## 快速使用

**聊天工具**　開啟技能的 `SKILL.md`，下載後上傳至 ChatGPT、Gemini 等工具，或將全文貼入對話。若技能還需要腳本或參考檔，依個別說明一併提供。只有文字對話時，可以要求設計或程式碼，實機驗收需有能執行專案的環境。

**開發工具**　下載[整個技能庫](https://github.com/SeanChen0617/AI_Skills/archive/refs/heads/main.zip) 並解壓縮，或使用 Git 取得。

```sh
git clone https://github.com/SeanChen0617/AI_Skills.git
```

將 `skills/` 下選定的技能資料夾整份複製到目標專案。以下以第一個技能為例。

|工具|專案內的安裝位置|呼叫方式|
|---|---|---|
|Codex| `.agents/skills/godot-25d-rpg/` | `$godot-25d-rpg` |
|Claude Code| `.claude/skills/godot-25d-rpg/` | `/godot-25d-rpg` |
|GitHub Copilot| `.github/skills/godot-25d-rpg/` | 請支援 Agent Skills 的版本使用指定技能 |
|Cursor 或其他可讀檔的 AI| 任意可讀取的專案路徑 | 在提示中指定完整的 SKILL.md 路徑 |

若工具未自動辨識，先確認技能目錄下直接放著 `SKILL.md`，再請 AI 讀取該檔。外掛與執行環境需依技能需求另行準備。

### 第一個範例

> 請使用 godot-25d-rpg，依我附上的地圖 JSON，檢查村莊到首領房的路線。先列出必要機關與可能卡關的位置，區分已執行的測試及推測。這次只做檢查。

### 更新與交接

在技能庫執行 `git pull --ff-only`，比較目標專案內的版本後再同步。複製出去的技能不會自動更新。換 AI 時附上技能檔、已完成項目、專案版本與測試結果。執行任何附帶腳本前先檢視其內容。

## 新增技能

依照[維護指南與範本](CONTRIBUTING.md)建立技能，再執行 `python3 tools/catalog.py` 更新上方目錄。
