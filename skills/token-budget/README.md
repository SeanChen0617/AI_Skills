# Token 節省與預算治理

分類｜效率與成本控制
用途｜在 Claude Code、Codex 與 Antigravity 間統一輸入壓縮、批次並行、雙軌精簡回報與模型分級，降低 Token 消耗。

## 使用前準備

本技能為純規則型 `SKILL.md`，不需金鑰或付費 API，開箱即可使用。

- **選用相依**：`rtk`（[Rust Token Killer](https://github.com/rtk-ai/rtk)，Apache-2.0 授權），可在終端自動壓縮 `git`、測試與建置輸出。
  ```sh
  brew install rtk
  rtk --version
  # 依需要啟用全域 hook（建議先加 --dry-run 檢視將修改的檔案）
  rtk init -g --agent claude --auto-patch --dry-run
  rtk init -g --codex --dry-run
  ```
- 若未安裝 `rtk`，技能仍會自動退回原生靜默旗標（如 `--quiet`、`--stat`）與行號分段讀檔。

## 三工具安裝與呼叫

將整個 `skills/token-budget/` 資料夾複製到各工具的技能目錄（保留 `SKILL.md` 與 `README.md`）：

| 工具 | 本機全域安裝路徑 | 呼叫範例 |
|---|---|---|
| Claude Code | `~/.claude/skills/token-budget/` | `/token-budget` 或於提示指定套用 `token-budget` |
| Codex | `~/.codex/skills/token-budget/`（專案級可放 `.agents/skills/token-budget/`） | `$token-budget` |
| Antigravity | `~/.gemini/config/skills/token-budget/` | 於提示指定「套用 `token-budget` 技能」或自動觸發 |

## 呼叫範例

> 請套用 token-budget 技能處理本次任務：先查 docs/architecture/INDEX.md 定位章節再讀檔，測試以 --quiet 模式執行，完成後以精簡繁中回報關鍵結果與未測項。

> Use token-budget for this subagent task. Return only the structured summary (PR / SHA / 結果 / 風險 / 未測項) without pasting full logs.

## 預期效益與限制

- **預期效益**：搭配 `rtk` 與靜默測試輸出可大幅縮減終端 log 佔用的輸入上下文；透過索引行號讀檔、單回合並行與防重工減少無效回合；雙軌精簡回報壓低輸出與跨代理傳遞的 Token 成本。
- **限制**：本技能屬於行為紀律，實際節省幅度取決於各工具是否遵守提示、專案是否備妥索引檔，以及是否搭配 `rtk` hook。模型分級需由呼叫端（協調者或工具設定）實際切換對應模型或推理等級。壓縮輸出時，失敗 log 仍須完整傾倒以免遺漏除錯資訊。
