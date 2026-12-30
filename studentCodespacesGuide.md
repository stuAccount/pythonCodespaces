# 學生操作說明｜Python GitHub Codespaces

課程使用瀏覽器中的 VS Code 與 Python 3.11，不需要另外在學校電腦安裝 Python、Docker 或 VS Code。

- [教師課程](https://github.com/ytlLab/pythonCodespaces)
- [我的 Codespaces](https://github.com/codespaces)
- [Google Classroom](https://classroom.google.com/)

## 一、第一次上課（只做一次）

1. 登入自己的 GitHub 帳號，開啟教師課程，點 Fork → Create fork。Owner 選自己，保留 pythonCodespaces 名稱與 main 分支。
2. 到自己的 GitHub Fork，確認網址是自己的帳號，而非 ytlLab。
3. Code → Codespaces → Create codespace on main，選 2-core（若能選擇）。等待環境建置，不要重複建立。
4. 左側 Explorer 要看到 courseMaterials 和 exercises。所有章節均在 courseMaterials。
5. 閱讀 [ch00](courseMaterials/ch00.md)，完成第一堂課。

第一次建置可能需數分鐘。核心尚未出現時等待 Python/Jupyter 擴充功能載入；若 Recovery Mode 或長時間失敗，通知教師。

## 二、每次上課：手動更新教材

### 第一步：更新 GitHub Fork

1. 進入自己的 pythonCodespaces GitHub 網頁，選 main。
2. 點 **Sync fork → Update branch**。若顯示已是最新版，可以直接進下一步。
3. 若要求解決 conflicts 或出現「Discard commits」，停止並通知教師；不要丟棄自己的提交或強制更新。

### 第二步：更新 Codespaces

1. 前往 [我的 Codespaces](https://github.com/codespaces) 開啟原本環境，不需重新 Fork 或 Create。
2. 儲存開啟中的 Notebook，備份重要成果；確認 VS Code 左下角分支為 main。
3. 左側 Source Control → … → **Pull**。教師也可統一要求 Terminal 執行：

```bash
git fetch origin main && git merge --ff-only --no-overwrite-ignore FETCH_HEAD
```

這組指令先抓取自己的 Fork，再只允許快轉，且防止同名被忽略檔案遭覆寫。Git 若拒絕或發生衝突，請保留現況並通知教師；不要用 reset、clean、force 或 Sync Changes 解決。首次從舊版遷移請由教師依 [遷移步驟](teacherUpdateGuide.md) 協助。

4. 確認更新成功，再開啟 courseMaterials 當週講義。注意：**只完成 GitHub 的 Sync fork，不代表已更新 Codespaces**。

## 三、實作

先閱讀 courseMaterials/chXX.md，再在 courseMaterials/chXX.ipynb 按右鍵 Copy，於外層 exercises 按右鍵 Paste，重新命名為 chXXPractice.ipynb。若同名已存在，不覆蓋；繼續使用舊作業或另存新版本。

開啟個人 Notebook，右上角 Select Kernel，選 Python 3.11 (課程)，或 .venv/bin/python 對應核心。

- Shift+Enter：執行目前儲存格。
- Ctrl+S：儲存。
- Interrupt：停止執行。
- Restart Kernel：重啟；第 7 章起必須重跑第一個初始化格。

第 7～17 章的初始化格會自動切換至 work/chXX。範例素材複製至該目錄，不覆寫已有資料。第 8 章使用 work/ch08/projectHello。不要直接修改 courseMaterials 中的專案範本。進階套件依教師指示使用 %pip，勿自行 Run All；有些程式格是錯誤展示、互動輸入、需要素材或連外模型。

## 四、Google Classroom 繳交

1. 在 exercises 完成 Notebook，按 Ctrl+S，保留必要的執行結果。
2. 在檔案總管對個人 Notebook 按右鍵 → Download。
3. 進入 Google Classroom 的當週指定作業，新增檔案，選取下載的 .ipynb。
4. 若教師要求其他文件或圖表，從 work/chXX 下載並一起上傳。
5. 確認已附加正確檔案，按繳交。

exercises 與 work 的個人檔案預設不提交 GitHub；Google Classroom 是正式繳交管道。公開 Fork 不可提交個資、API 金鑰、私密圖片或音訊。舊版已追蹤的作業不會因新版 .gitignore 自動解除追蹤；不要強制加入新作業，也不要誤用 GitHub 作為私人備份。請額外下載備份重要成果。

## 五、下課

先儲存、繳交、備份；在 [我的 Codespaces](https://github.com/codespaces) 找到原環境，點 … → Stop codespace。不要 Delete；不要只關瀏覽器。停止仍會消耗儲存額度，請避免建立多個不必要的 Codespace。額度不足時通知教師，不自行啟用付費。

## 六、常見問題

| 問題 | 處理方式 |
|---|---|
| 教材仍是舊版 | 檢查是否先 Sync fork 再 Pull，並在 main 分支 |
| Git 顯示衝突 | 停止，先備份，請教師協助；不強制覆寫 |
| 找不到核心 | 等待擴充功能，選 .venv/bin/python；仍錯誤請通知教師 |
| 找不到素材 | 先執行初始化格，將教師提供的素材上傳到 work/chXX |
| 作業不能繳交 | 確認下載 .ipynb、正確作業及按下繳交 |
| 需要 API 金鑰 | 教師指定合法服務才使用 Codespaces Secrets，不放在 Notebook |
| 教師更新環境 | 先備份，依教師指示重建容器 |

官方：[Sync fork](https://docs.github.com/en/pull-requests/how-tos/work-with-forks/syncing-a-fork)｜[Codespaces 原始檔控制](https://docs.github.com/en/codespaces/developing-in-a-codespace/using-source-control-in-your-codespace)｜[停止與重新啟動](https://docs.github.com/en/codespaces/developing-in-a-codespace/stopping-and-starting-a-codespace)
