# Flask Multi-Database API 範本 (MariaDB & MS SQL Server)

這是一個使用 Flask 和 Flask-SQLAlchemy 建立的 API 應用程式範本，用於示範如何同時連接和操作 MariaDB 和 MS SQL Server 資料庫。

## 功能

-   **Flask**: 輕量級的 Web 框架。
-   **Flask-SQLAlchemy**:強大的 ORM，簡化資料庫操作。
-   **多資料庫綁定**: 同時管理對 MariaDB 和 MS SQL Server 的連線。
-   **環境變數**: 使用 `.env` 檔案安全地管理敏感設定。
-   **RESTful API**: 提供新增和查詢資料的範例端點。

## 前置需求

1.  **Python 3.8+**
2.  **Pip** (Python 套件安裝程式)
3.  **MariaDB Server**: 確保已安裝並正在執行。
4.  **MS SQL Server**: 確保已安裝並正在執行。
5.  **ODBC Driver for SQL Server**: **極為重要**。您必須安裝與您的作業系統和 SQL Server 版本相容的 ODBC 驅動程式。您可以從 [微軟官網](https://docs.microsoft.com/en-us/sql/connect/odbc/download-odbc-driver-for-sql-server) 下載。

## 安裝與設定

1.  **建立並啟用虛擬環境**:
    ```bash
    # 建立虛擬環境
    python -m venv .venv

    # 在 Windows 上啟用
    .venv\Scripts\activate

    # 在 macOS/Linux 上啟用
    source .venv/bin/activate
    ```

2.  **安裝 Python 套件**:
    ```bash
    pip install -r requirements.txt
    ```

3.  **設定環境變數**:
    -   將 `.env` 檔案中的預留位置值 (`your_..._user`, `your_..._password` 等) 替換為您自己的 MariaDB 和 MS SQL Server 的實際連線資訊。
    -   請確保您在兩個資料庫中都已建立了對應的資料庫 (例如 `testdb_maria` 和 `testdb_mssql`)。
    -   確認 `.env` 中的 `MSSQL_DRIVER` 名稱與您安裝的 ODBC 驅動程式完全相符。

## 如何執行

完成設定後，在終端機中執行以下命令：

```bash
python app.py
```

伺服器啟動時，它會自動檢查並在您的 MariaDB 和 MS SQL Server 中建立所需的資料表 (`items_maria` 和 `items_mssql`)。

伺服器將會在本機的 `5000` 連接埠上執行。

## API 端點

您可以使用 `curl` 或任何 API 測試工具 (如 Postman) 來與 API 互動。

### MariaDB

-   **獲取所有項目**
    ```bash
    curl http://127.0.0.1:5000/mariadb/items
    ```

-   **新增一個項目**
    ```bash
    curl -X POST -H "Content-Type: application/json" -d '{"name": "item_from_maria"}' http://127.0.0.1:5000/mariadb/items
    ```

### MS SQL Server

-   **獲取所有項目**
    ```bash
    curl http://127.0.0.1:5000/mssql/items
    ```

-   **新增一個項目**
    ```bash
    curl -X POST -H "Content-Type: application/json" -d '{"name": "item_from_mssql"}' http://127.0.0.1:5000/mssql/items
    ```
