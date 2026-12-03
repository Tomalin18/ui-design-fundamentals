# UI Design Fundamentals v1.0

跨 Web、App、桌面與遊戲化介面的 AI UI 基礎品質 Skill。不是元件庫，不強制極簡風格，不會自動改寫專案。

## 安裝
解壓縮後將整個 `ui-design-fundamentals` 資料夾放入 Agent 支援的 skills 路徑，例如 Claude Code 的 `~/.claude/skills/` 或專案 `.claude/skills/`；Codex 可使用專案 `.agents/skills/`。不同版本與 IDE 的發現路徑可能不同，請以實際工具為準。亦可將資料夾保留於 repo 並在 AGENTS.md 指定其路徑。不要只複製 SKILL.md，因為它引用相對路徑的規範。

將 `adapters/AGENTS-snippet.md` 合併到專案 AGENTS.md（不要覆蓋原文件）；Claude Code 可合併同段至 CLAUDE.md，Cursor 可放入 alwaysApply rule。Skill 是否自動載入由 Agent 決定，這段明確指令可降低漏觸發風險。

## 使用
- 建立新頁面：依 ui-design-fundamentals 實作，保持既有 DESIGN.md。
- 審查：使用 ui-design-fundamentals 審查設定頁，只列已確認問題，不修改。
- 改善：修正商品列表所有已確認的 U01–U08 問題，保持功能及品牌，實際渲染驗收。

## 輔助掃描
`python3 ui-design-fundamentals/scripts/ui_scan.py ./src`

僅 Python 3 標準函式庫。掃描常見可疑字串及樣式；不是 AST、無法證明卡片嵌套或實際間距不一致，也不會自動修復。預設不因提示而失敗，可用 `--json` 取得結構化結果。人或 Agent 必須檢查上下文。執行 `python3 ui-design-fundamentals/scripts/test_ui_scan.py` 測試掃描器。

## 驗收
`evals/cases.json` 提供跨平台情境與預期行為，可用於不同 Agent 的 A/B 比較；尚未進行真實模型或 App 渲染基準測試。

## 來源與設計取捨
見 SOURCES.md。規範為原創綜整，未打包第三方原始 Skill 或素材。英文為 Agent 執行規範主要語言，中文 README 供使用者操作。規則適用任何語言的 UI。

## Install from GitHub

```bash
npx skills add Tomalin18/ui-design-fundamentals
```

For global installation add `-g`.
