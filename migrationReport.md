# 課程架構改版與測試報告

更新基準：2026-12-30 先前取得的教師 Git checkout，main SHA c69488089a63a9e9f7185b1e3e0ff54028dc7b43。本次嘗試確認遠端版本時憑證驗證失敗，未使用不安全的 TLS 設定；以該既有快照為基準。沒有寫入 GitHub。

## 1. 改版內容

- 將 18 份講義與 18 份 Notebook，以及 courseData、projectHello、章節 requirements、courseSupport、legacyImageAI 一次移入 courseMaterials。
- 移除舊自動同步程式、設定與排程/通知 Workflow，保留 Python 3.11 基礎環境、.devcontainer 的 postCreateCommand。移除原 notify.yml 意味不再通知 CourseHub；本版不依賴該服務。
- 只保留一份受 Git 管理的教材，不使用稀疏簽出、不需要另一個 Repository 或 GitHub Classroom。
- 11 個初始化格改為由當下位置向上找 courseMaterials/courseSupport.py；工作區在根目錄 work/chXX，要求素材不覆寫已有文件。ch08 在 work/ch08/projectHello 使用專案副本。
- README 與講義連結更新，學生手動 Sync fork 再 Pull，保留作業。exercises/ 的個人檔案預設忽略（舊受追蹤檔不會自動解除追蹤）。
- 原講義和 Notebook 的課程內容盡量保留。原本無法回應的關鍵字、Python 之禪及 GoogleNews 參考改為官方 Python 文件、PEP 20、PyPI；Medium 延伸閱讀增加官方回退連結。章節舊連結搬遷後網址改為 /blob/main/courseMaterials/chXX.md 或 .ipynb；舊書籤須更新。
- 既有學生另依 [遷移指南](teacherUpdateGuide.md) 操作。

## 2. 十八章路徑檢查

| 章 | 路徑 |
|---|---|
| ch00 | Python 3.11 核心、基礎套件；無讀取本地素材 |
| ch01 | 純 Python；無本地素材 |
| ch02 | 互動輸入；無本地素材 |
| ch03 | 迴圈及輸入；無本地素材 |
| ch04 | 字典、互動遊戲；無本地素材 |
| ch05 | 集合及元組；無本地素材 |
| ch06 | 函式；無本地素材 |
| ch07 | courseMaterials/courseData/ch07 → work/ch07（UTF-8、CP950、Python 範例） |
| ch08 | courseMaterials/projectHello → work/ch08/projectHello（模組及專案） |
| ch09 | courseMaterials/requirements/ch09.txt；輸出 work/ch09 |
| ch10 | requirements/ch10.txt；下載及輸出 work/ch10 |
| ch11 | work/ch11（JSON、CSV）；外部 API 選修 |
| ch12 | requirements/ch12.txt；work/ch12（record1.wav、語音輸出） |
| ch13 | requirements/ch13.txt；courseData/ch13 → work/ch13；額外字典與選用遮罩 |
| ch14 | requirements/ch14.txt；work/ch14 資料集與 QA YAML |
| ch15 | work/ch15 授權影像、模型與輸出 |
| ch16 | work/ch16 授權影片、圖片、模型與輸出；legacyImageAI.md 同資料夾 |
| ch17 | requirements/ch17.txt；work/ch17 圖片、MediaPipe 模型 |

第 7～17 章第一格皆經實際執行確認位置。第 1～6 章 Notebook 程式內容不變，講義相對連結檢查通過。第 0 章 Notebook 操作提示已改為 Google Classroom。第 9、10、12、13、14、17 章 requirements 路徑加引號，支援含空白的工作區名稱。外部服務可能下架、需金鑰、不同地區權限或版本；不以連結存在代表程式可即時完成。

## 3. 課前需準備的教材素材 / 憑證

原 GitHub ZIP 只有講義與 Notebook、GitHub Actions，沒有教師 Google Drive 連結中的二進位素材；未擅自下載第三方或私人資料。第 7、13 章新增自製小型範例，因此不是原 Google Drive 素材。其餘資料應由教師事先取得授權、下載後放到指定章節資料夾，不需掛載 Google Drive。

| 章節 | 所需項目 | 位置／備註 |
|---|---|---|
| ch07 | 教師文章（可替換） | work/ch07/input.txt；原連結於講義 |
| ch09 | 新聞搜尋服務 | 可使用內建模擬資料，不將模擬資料誤認為真實新聞 |
| ch10 | 圖片搜尋金鑰（選修） | GOOGLE_SEARCH_API_KEY、GOOGLE_SEARCH_CX_ID、SERPAPI_KEY；不得填入 Notebook；若無權限跳過 |
| ch11 | 氣象 API 憑證（選修） | CWA_API_KEY，學生必須取得合規授權 |
| ch12 | record1.wav | work/ch12；教師提供授權聲音，勿上傳學生敏感資訊 |
| ch13 | dict.txt.big.txt（原 GitHub 下載）、heart.png（選填） | work/ch13；已附文字樣本，遮罩可缺省 |
| ch14 | ChnSentiCorp_htl_all.csv、hospitalQA.yml | work/ch14；資料集有原下載指令，QA 檔需教師提供；原 Drive 連結保留於 Notebook |
| ch15 | person12.jpg、person1.jpg、obama.jpg、sample1.jpg～sample3.jpg、catch.jpg、david1.jpg、bear1.jpg、bear2.jpg、member/ | work/ch15；名稱可依本班合法素材調整；不得使用學生人臉作公開身份辨識。舊 face_engine 模型 .dat 僅歷史參考 |
| ch16 | img3.jpg、img1.jpg、traffic-mini.mp4、text1.jpg、ad1.jpg 及 4 張車牌示例圖 | work/ch16；車牌需用匿名/合成圖片，非真實個資 |
| ch17 | person1/2.jpg、hand1～4.jpg、pose1/2.jpg、object1/2.jpg | work/ch17；原 Unsplash 網址可嘗試下載，失效改手動供應有授權的同名素材；模型需來源可用 |

## 4. 本次驗證範圍

| 驗證 | 結果 |
|---|---|
| 18 份 Notebook JSON、379 個 IPython 程式格語法 | 通過 |
| 141 個 ch01–06 程式格，模擬輸入 | 134 正常，7 個為原教材預期例外 |
| ch07–08 全部 51 個程式格 | 通過；module-4.py 故意在子行程展示 NameError |
| 33 次 ch07–17 初始化（根目錄、exercises、work） | 通過 |
| 素材複製、CP950、專案模組、原檔雜湊不變 | 通過 |
| Git 模擬 Sync fork → 本機快轉、忽略檔與舊追蹤作業保留 | 通過 |
| Git 同名忽略檔衝突、分歧提交拒絕更新 | 通過 |
| .devcontainer JSON、setup.sh Bash 語法、VS Code JSON | 通過 |
| README、講義、Notebook 相對路徑 | 82 個本地連結通過（scripts/validateLinks.py） |
| ch00 文字、表格、圖表（部分環境）及 ch09 Excel、ch11 CSV、ch14 FAQ 備用格 | 通過；ch00 完整環境仍需 Python 3.11 及 requests |
| 外部 URL | 見 [外部連結檢查清單](scripts/testResults/externalLinkAudit.csv)，共 92 個唯一 URL：65 個文件連結 HEAD HTTP 200、1 個 Medium HEAD HTTP 403（附官方 Python 字典替代連結）、26 個執行時服務／下載 URL 已盤點但未呼叫。不以 HEAD 回應證明教材權限或程式成功 |
| 正式 Codespaces、Python 3.11 全環境、Classroom 真實繳交 | 尚未實機驗證 |
| ch09–17 的實際外部 API、大型 AI 模型、下載、金鑰與套件安裝 | 尚未全部實測 |

測試 Python 3.12.16，沒有可用 Docker / Python 3.11 容器，故未聲稱正式建置或所有外網格均成功。禁止將個資或秘密加入公開 Fork。外部 Python 套件間可能有相依衝突，先依章節測試。
