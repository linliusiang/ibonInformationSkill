---
name: ibon Information Skill
description: "提供 AI 存取與查詢 ibon 相關設定檔 (API 127.0.0.1:9846) 的 Agent Skill，支援查詢機台整體環境版本 (store_data_DVersion) 及機台清單 (store_data_GD) 等巨量資料庫內容。"
---

# ibon Information Skill

這個 Skill 主要提供 AI Agent 快速且安全地存取 `http://<IP>:9846` 所提供的中介層資料庫 API。
目前支援的查詢包含：
1. **機台端整體環境版本** (`store_data_DVersion`)
2. **ibon 機台清單** (`store_data_GD`)

所有查詢皆透過 API 金鑰 (API Key) 保護，AI 透過本 Skill 內建的 Python script 即可輕易呼叫，並支援引數化來分頁與條件篩選。

> [!IMPORTANT]
> **AI AGENT INSTRUCTION:**
> **使用此 Skill 前，必須先向使用者確認目標 API 的 IP 位址，並驗證 API 資訊！**
> 1. 預設的 `127.0.0.1` 只是範例，實際連線的 IP 是可以變動的。如果使用者沒有主動提供 IP，你必須停止並詢問使用者：「請問這次要查詢的 API IP 位址為何？（例如 127.0.0.1）」。
> 2. 確認 IP 後，必須先存取 `http://<IP>:9846/openapi.json`，並驗證以下資訊：
>    - 抬頭 (title) 必須為 `"ibon Data Access API for AI"`。
>    - 中介層資料庫 API 版號 (version) 必須與目前的 Skill 相符 (目前此 Skill 對應的版本為 `1.0311.115`)。
>    **若不符合，請提醒使用者並停止使用此 Skill。**
> 3. 確認無誤後，再執行腳本進行查詢，帶入 `--host <IP>` 參數。

## 環境準備 (Setup)

由於 API 存取需要認證授權，請確保你在執行前：
1. 確認已安裝依賴套件結構：
   ```bash
   pip install -r d:/RootSiang/ibonInformationSkill/requirements.txt
   ```
2. 設定中介層 API Key：
   請複製 `.env.example` 為 `.env`，並填寫 `IBON_API_KEY` 與 `IBON_API_HOST` (如果在腳本不帶 `--host` 參數，則會抓取 `IBON_API_HOST`)：
   ```env
   IBON_API_KEY=your_api_key_here
   IBON_API_HOST=127.0.0.1
   ```

## 執行方式與工具 (Usage)

您可以使用本技能提供的 python 腳本 `scripts/query_api.py` 來進行查詢。

### 1. 測試 API 連線
```bash
python d:/RootSiang/ibonInformationSkill/scripts/query_api.py --host 127.0.0.1 --endpoint ping
```

### 2. 查詢機台環境版本 (DVersion)
根據支援的參數，你可以查詢特定時間區間的版本：
```bash
python d:/RootSiang/ibonInformationSkill/scripts/query_api.py \
  --host 127.0.0.1 \
  --endpoint store_data_DVersion \
  --skip 0 \
  --limit 100 \
  --params '{"App_Date_start": "2024-01-01", "App_Date_end": "2024-12-31"}'
```

### 3. 查詢機台清單 (GD)
支援超過兩萬筆大資料，並提供以下篩選條件：
- `Store_id` (字串): 店號
- `Store_Name` (字串): 店名
- `PCIP` (字串): 機台 IP 位址
- `Pc_in_store` (整數): 店舖第幾台機台 (0為第一台, 1為第二台)
- `Store_status` (整數): 機台最新狀態 (例如 0正常對外營業, 1未開幕等)

範例查詢：
```bash
python d:/RootSiang/ibonInformationSkill/scripts/query_api.py \
  --host 127.0.0.1 \
  --endpoint store_data_GD \
  --skip 0 \
  --limit 50 \
  --params '{"Store_id": "112233", "Store_status": 1}'
```

## 參數與回傳結構

`query_api.py` 的參數列表：
- `--host`: 目標 API 的 IP 位址 (預設會從 `.env` 的 `IBON_API_HOST` 讀取，若無則為 `127.0.0.1`)。
- `--endpoint`: 目標 API 端點，支援 `ping`, `store_data_DVersion`, `store_data_GD`。
- `--skip`: 查詢的起始筆數 (預設 0)。
- `--limit`: 查詢的筆數限制 (預設 100)。
- `--params`: 篩選參數，請提供 JSON 格式字串。例如 `{"Store_id": "112233"}`。

輸出：
JSON 格式字串，直接印在標準輸出上，便於 AI Agent 擷取、整理並回答給使用者。
