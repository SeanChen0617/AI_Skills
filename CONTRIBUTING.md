# 新增與維護技能

每個技能使用獨立資料夾。技能本身的指令寫入 SKILL.md，給使用者閱讀的安裝方式和範例寫入 README.md。目錄程式只使用 Python 3.8 以上標準函式庫。

## 1. 建立資料夾

在儲存庫根目錄執行，將 my-skill 換成新名稱。也可以用檔案管理員複製範本，移除 .example 副檔名。

```sh
mkdir skills/my-skill
cp templates/SKILL.md.example skills/my-skill/SKILL.md
cp templates/README.md.example skills/my-skill/README.md
```

## 2. 填寫兩份文件

- 資料夾與 SKILL.md 的 name 一致，使用小寫英文字母、數字和單一連字號，最長 64 字元。依範本使用單行 description，說明何時應使用它。
- README.md 保留一個一級標題、單行「分類｜」和「用途｜」。補上輸入、工具、可直接使用的提示、預期成果與限制。若有外部依賴，註明取得方式及授權。
- 視需要附加 scripts/、references/ 或 assets/。技能內以相對路徑引用，避免綁定特定使用者電腦。請勿提交金鑰或私人資料。

## 3. 更新目錄並驗證

```sh
python3 tools/catalog.py
python3 tools/catalog.py --check
git diff -- README.md
```

程式掃描 skills/ 下一層的資料夾，按分類與標題排序，只改寫首頁兩個 catalog 標記間的內容。新增、改名、移除技能或更改摘要後都要重新執行。檢查模式只核對基本欄位與目錄同步狀態，仍需實際試用提示並記錄未驗證的工具。

## 4. 一起提交

確認技能目錄與首頁連結都正確，將技能檔案和更新後的根目錄 README.md 一起提交。從其他專案移入的技能請保留來源與授權資訊。
