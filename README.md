# 進階程式設計｜Python

高二下 GitHub Codespaces 版。使用瀏覽器中的 VS Code、Python 3.11 與 Jupyter Notebook 進行實作。

## 開始上課

- [學生操作說明](studentCodespacesGuide.md)
- [我的 Codespaces](https://github.com/codespaces)
- [Google Classroom](https://classroom.google.com/)

第一次：登入 GitHub → Fork [教師 Repository](https://github.com/ytlLab/pythonCodespaces) → 自己的 Fork → Code → Codespaces → Create codespace on main（2-core）→ 等待環境建置。

每次上課：

1. 在自己的 GitHub Fork（main）按 **Sync fork → Update branch**；若已是最新版即可跳過。
2. 開啟原本的 Codespaces，確認目前是 main；在 Source Control 的 … 選 **Pull**，或在終端機執行 `git fetch origin main && git merge --ff-only --no-overwrite-ignore FETCH_HEAD`。只有這一步完成後，Codespaces 才會取得最新版。
3. 展開 `courseMaterials/` 閱讀當週講義，將 Notebook 複製到 `exercises/` 再實作。選擇 Python 3.11 (課程)，Shift+Enter 逐格執行。
4. Ctrl+S 儲存，右鍵個人 Notebook → Download，在 Google Classroom 當週作業上傳並繳交。
5. 備份重要資料、停止 Codespace（不要 Delete）。

**課程規則：只在 exercises/ 或 work/ 操作自己的程式及資料，不修改 courseMaterials/ 及系統設定。** 遇到 Git 更新衝突立即停止並通知教師，不丟棄本機修改。既有練習若需新版，另存新檔，不直接覆蓋。

## 資料夾

| 位置 | 用途 |
|---|---|
| courseMaterials/ | 唯一教師教材；章節、內建素材與進階套件清單 |
| exercises/ | 個人 Notebook、專案作業；預設忽略，不上傳 GitHub |
| work/ | 第 7 章起初始化產生的個人章節資料、模型與輸出 |
| .devcontainer/、.vscode/、scripts/、requirements.txt | 開發環境及測試（Explorer 預設隱藏） |

## 課程目錄

在 GitHub 可閱讀講義及預覽 Notebook；正式實作請複製 Notebook 到 exercises/。

| 章節 | 講義 | Notebook 範本（複製後實作） |
|---|---|---|
| ch00 | [開發環境](courseMaterials/ch00.md) | [實作](courseMaterials/ch00.ipynb) |
| ch01 | [基本語法](courseMaterials/ch01.md) | [實作](courseMaterials/ch01.ipynb) |
| ch02 | [判斷式](courseMaterials/ch02.md) | [實作](courseMaterials/ch02.ipynb) |
| ch03 | [迴圈](courseMaterials/ch03.md) | [實作](courseMaterials/ch03.ipynb) |
| ch04 | [字典](courseMaterials/ch04.md) | [實作](courseMaterials/ch04.ipynb) |
| ch05 | [集合](courseMaterials/ch05.md) | [實作](courseMaterials/ch05.ipynb) |
| ch06 | [函式](courseMaterials/ch06.md) | [實作](courseMaterials/ch06.ipynb) |
| ch07 | [檔案系統](courseMaterials/ch07.md) | [實作](courseMaterials/ch07.ipynb) |
| ch08 | [物件導向程式開發](courseMaterials/ch08.md) | [實作](courseMaterials/ch08.ipynb) |
| ch09 | [網路新聞資料蒐集](courseMaterials/ch09.md) | [實作](courseMaterials/ch09.ipynb) |
| ch10 | [多媒體圖片影片下載](courseMaterials/ch10.md) | [實作](courseMaterials/ch10.ipynb) |
| ch11 | [網頁 request 應用（JSON）](courseMaterials/ch11.md) | [實作](courseMaterials/ch11.ipynb) |
| ch12 | [語音文字處理](courseMaterials/ch12.md) | [實作](courseMaterials/ch12.ipynb) |
| ch13 | [基本自然語言處理](courseMaterials/ch13.md) | [實作](courseMaterials/ch13.ipynb) |
| ch14 | [進階自然語言處理](courseMaterials/ch14.md) | [實作](courseMaterials/ch14.ipynb) |
| ch15 | [臉部辨識分析](courseMaterials/ch15.md) | [實作](courseMaterials/ch15.ipynb) |
| ch16 | [圖片內容偵測](courseMaterials/ch16.md) | [實作](courseMaterials/ch16.ipynb) |
| ch17 | [多媒體機器學習](courseMaterials/ch17.md) | [實作](courseMaterials/ch17.ipynb) |

## 教師維護

- 在 `courseMaterials/` 修改原始講義與 Notebook，Commit/Push 到教師 main。學生依上課流程手動更新；沒有任何自動同步、排程或 Actions。
- 不要在教師版本加入學生的個人練習檔或 work/ 資料，以避免與學生同名作業衝突。
- 修改 .devcontainer 或基礎套件後，通知學生備份並依教師指示 Rebuild Container。
- 進階套件只於相關章節安裝，外部 API、下載及大型 AI 模型須在課前試跑。
- [教師上傳及既有環境遷移](teacherUpdateGuide.md)｜[架構及測試報告](migrationReport.md)

## 參考書籍
Python自學聖經：從程式素人到開發強者的技術、實戰與AI應用大全（ISBN：9786263249097）

Python實戰聖經：用簡單強大的模組套件完成最強應用（ISBN：9789865029920）
