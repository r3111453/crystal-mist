# 核心及近期回歸測試
Python 3、Playwright、Chromium（多數腳本預設 /usr/bin/chromium）。腳本從自身位置定位遊戲根目錄。部分舊測試需對應歷史 ZIP（腳本內列 /mnt/data/files 路徑）或修改版本斷言與地圖數量；不得為讓測試通過而放寬原有安全條件。需要的舊包從私人檔案庫取回，先核對 SHA。測試鉤子只注入測試頁，不部署。

本版實際執行：test427、test36world、test426、test425、test422quiet、test407、test411network、test425migration，輸出合併到 LATEST_RESULTS.log。其他未重跑。test427 依賴 test425.py 與 V4.2.6 私人舊包。

歷史版本的其他腳本及日誌可由 V4.2.4 或更早私人完整 ZIP 取回。每次開發按需要增刪腳本，全部檔案數不得超過100，優先保留核心安全、地圖、背景、校時、版本、序號、相容、當前劇情及遷移測試。不要累加歷史日誌；合併最新一輪，重要舊測試證據回查舊包。
