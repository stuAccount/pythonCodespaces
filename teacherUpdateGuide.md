# 教師更新與既有環境遷移指南

新版採用單一 Repository、單一 courseMaterials、手動 Sync fork / Pull、Google Classroom 繳交。

## 一、教師更新 GitHub（既有 Repository）

目標仍為 https://github.com/ytlLab/pythonCodespaces 的 main 分支，保留既有 Git 歷史、Fork 關係及網址。

**重要：直接上傳 ZIP 的新檔案並不會刪除 GitHub 上舊版的根目錄章節。** 若只覆蓋上傳，會再次產生重複教材。請使用以下批次更新方式（建議）；不必建立新 Repository。

### 建議：用完整遷移 patch 更新既有 Repository

1. 先備份教師的原始教材；確認在教師 ytlLab/pythonCodespaces 的 main，不是學生 Fork。將另附的 pythonCodespacesManualSync.patch 上傳到本機 Git 專案或教師 Codespace 的外層根目錄。
2. 在 Terminal 檢查版本與狀態（若有未儲存、未提交的其他修改，請先備份及處理）。

```bash
git status --short
git rev-parse HEAD
git apply --check pythonCodespacesManualSync.patch
```

本 patch 依原始 Git 快照 c69488089a63a9e9f7185b1e3e0ff54028dc7b43 製作。若檢查失敗（例如已經上傳舊自動同步更新），停止，請先比對差異；不要強制套用。

3. 檢查通過後：

```bash
git apply --index pythonCodespacesManualSync.patch
git diff --cached --stat
git status --short
```

4. 檢查所有 staged 變更確實是課程檔案移動、新增、修改及舊同步工具刪除；不提交 patch 本身或其他工作。用 Source Control Commit，確認推送目的地是教師 main 後 Push（由教師自行操作）。例：Commit 訊息「改為單一教材目錄與手動同步」。
5. 教師若使用舊 Codespace，保存及備份重要資料，依下列學生遷移步驟處理舊本機鏡像，再 Rebuild Container，讓新 devcontainer 設定生效。

### 若要使用 ZIP 上傳

將 ZIP 解壓後的所有內容放在現有 Repository 根目錄，不要多放一層資料夾。除了上傳新檔案，**必須同時移除舊版根目錄的 ch00～ch17.md/ipynb、courseData/、projectHello/、requirements/（不是 requirements.txt）、courseSupport.py、legacyImageAI.md、autoSyncGuide.md、courseSyncConfig.json、syncTest.md、scripts/syncTeacherMaterials.py、scripts/testAutoSync.py**。
舊版 .github/workflows/notify.yml 是另外通知 CourseHub 的 Action，本版不使用，需移除；若原本依賴該通知功能，請另外評估是否保留。若曾套用之前的精簡方案，另移除 scripts/studentLayout.py、scripts/testStudentLayout.py。不刪除學生作業、work/ 或 .git 歷史。建議使用 patch，使移動和刪除能在同一個 Commit 完成，避免學生同步到半套版本。

## 二、新學生

第一次 Fork 新版教師 Repository，開啟自己的 Codespace 即可。以後每次上課先 Sync fork，再 Pull；不須額外設定 Actions。

## 三、已有舊版學生 Codespaces

老師先完成新版推送，確認自己的 GitHub 頁面 courseMaterials 已有所有章節，再協助測試學生。

1. 舊環境先 Ctrl+S 並下載備份 exercises/ 與 work/ 中所有重要作業和資料。若曾修改外層教材或舊 teacherMaterials，也先備份（尤其 teacherMaterials/exercises 或 work）。不要 Delete 舊 Codespace。
2. 在學生自己的 GitHub Fork（main）按 Sync fork → Update branch。若有衝突或出現 Discard commits，停止，找老師處理。
3. 在原 Codespaces 的 main 於 Terminal 執行：

```bash
git fetch origin main && git merge --ff-only --no-overwrite-ignore FETCH_HEAD
```

若拒絕更新，保留現況，請教師處理，不使用 reset、clean、force。如果曾套用舊版稀疏目錄方案，教師確認其規則和備份後才使用 git sparse-checkout disable，再重新嘗試。
4. 若仍有舊的 teacherMaterials/，先確認所有學生內容已備份，關閉該資料夾中所有 Notebook，再把舊鏡像改名為 teacherMaterialsBackup-日期（檔案總管若看不到，可在 Terminal 使用 ls -a；不直接刪除）。新版不再讀取舊鏡像。
5. 按 Ctrl+Shift+P → Codespaces: Rebuild Container（或 Dev Containers: Rebuild Container）；舊版 lifecycle 設定曾自動啟動同步，這次要重建一次。保留原 Codespace，不刪除環境；重建前務必下載備份。
6. 確認 courseMaterials、exercises、work 如預期，舊作業仍存在。重新選取 Python 3.11 核心；執行 ch00 新副本測試。

已建立的 ch07～ch17 舊練習副本仍含舊版初始化。**不會自動改寫學生既有 Notebook**：先另存一份舊作業，再將新教材的第一個程式格複製到舊副本（替換原本初始化）；第 8 章另將專案初始化格的 project_path 改為 WORK_DIR / "projectHello"。重啟 Kernel，再逐格執行。不要覆蓋學生其他內容。

## 四、課前驗收

在教師測試 Codespace（Python 3.11）開啟 Terminal 執行：

```bash
.venv/bin/python scripts/checkEnvironment.py
.venv/bin/python scripts/validateNotebooks.py
.venv/bin/python scripts/validateLinks.py
.venv/bin/python scripts/testBasicNotebooks.py
.venv/bin/python scripts/testCourseLayout.py
.venv/bin/python scripts/testManualSync.py
```

使用一個測試學生 Fork，驗證 Sync fork + Pull、ch00 版本/表格/圖表、第 7、8、13 章資料、下載 Notebook 及 Classroom 繳交。大型套件及外部 API 按章預先試跑；無授權金鑰不用硬執行。參見 [測試報告](migrationReport.md)。
