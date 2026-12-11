# 私人回歸測試
Python 3、playwright、Chromium（腳本預設 /usr/bin/chromium）。逐個執行 python DEV_TESTS/test3511history.py 等。測試在副本使用模擬 localStorage、時間及測試鉤子，正式 HTML 不修改。歷史測試保留 CSP；其餘因測試鉤子移除 CSP，不能當作真實防作弊證明。部分測試有活動固定日期和版本斷言，下版更新時需調整。這次整理僅改路徑，未重新執行測試；log 為前次保留結果。不得部署此目錄。

V3.6.0 已重跑 test3511update/reward/bg/history/checkpoint.py、test36.py、test36world.py、test36serial.py。舊測試名稱保留，更新其版本斷言；本輪 log 為 36-*.log。


V3.6.1 測試腳本移至私人資料夾，根目錄路徑調整。test361.py 的基準需將 V3.6.0 原始碼另解壓到與 V3.6.1 根目錄同層 `crystal-mist-v3.6.0/`。用實際字典模擬 fetch；其餘詳細限制見 TEST_REPORT。361-*.log 為本輪執行結果；整理路徑後再驗證代表腳本。不可部署。


V3.6.2 新增 test362balance.py（需相鄰舊版晶霧旅程目錄 crystal-mist-v3.6.1/）及 test362real.py。362-*.log 為本次回歸。更新測試假設下一版 3.6.3。


V3.6.3 test363.py：玩家貢獻與四語 UI、按需 DOM、基本寬度檢查，Playwright 模擬儲存與 fetch。


V3.6.4：test364content.py 為成功的靜態內容與四語模擬測試；test364seo.py 嘗試真實本機 HTTP（環境阻擋，非通過）。更新閘門測試下一版 3.6.5。364-*.log 為本輪重跑紀錄。

V3.6.6: run test366.py, test366update.py, test365bg.py. Cross-version test366.py expects adjacent crystal-mist-v3.6.5/index.html, skips that specific check if absent. Test hooks are injected only in tests; never deploy DEV_TESTS.

V3.6.7: test367.py, test365bg.py, test367update.py. Logs 367-*.log.

V3.6.8: test368.py, test367.py, test365bg.py, test368update.py; logs 368*.log.


V3.6.9：test369.py、test369update.py 為本版新增測試；369-*.log 為本輪實際輸出，另重跑 test368.py、test36world.py、test367.py、test365bg.py。test369.py 模擬勝利而非實際全戰鬥。


V3.7.0：test370.py、test370update.py 及 370-*.log，使用模擬儲存與導航，不是正式線上端到端。


V3.7.1：test371.py、test371update.py、371-*.log，既有Chromium測試腳本；模擬時間與儲存，不是正式網站。
