import os
from dotenv import load_dotenv

# 載入 .env 檔案中的環境變數
load_dotenv()

class Config:
    """應用程式組態"""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'a-very-secret-key'
    
    # SQLAlchemy 主要資料庫 (設為 MariaDB)
    MARIADB_USER = os.getenv('MARIADB_USER')
    MARIADB_PASSWORD = os.getenv('MARIADB_PASSWORD')
    MARIADB_HOST = os.getenv('MARIADB_HOST')
    MARIADB_PORT = os.getenv('MARIADB_PORT')
    MARIADB_DB = os.getenv('MARIADB_DB')
    
    SQLALCHEMY_DATABASE_URI = (
        f"mysql+mysqlconnector://{MARIADB_USER}:{MARIADB_PASSWORD}@"
        f"{MARIADB_HOST}:{MARIADB_PORT}/{MARIADB_DB}"
    )

    # SQLAlchemy 其他資料庫綁定 (設定 MS SQL Server)
    MSSQL_USER = os.getenv('MSSQL_USER')
    MSSQL_PASSWORD = os.getenv('MSSQL_PASSWORD')
    MSSQL_HOST = os.getenv('MSSQL_HOST')
    MSSQL_PORT = os.getenv('MSSQL_PORT', '1433')  # 默認 MSSQL 端口
    MSSQL_DB = os.getenv('MSSQL_DB')

    MSSQL_URI = (
        f"mssql+pymssql://{MSSQL_USER}:{MSSQL_PASSWORD}@"
        f"{MSSQL_HOST}:{MSSQL_PORT}/{MSSQL_DB}?tds_version=7.0"
    )

    SQLALCHEMY_BINDS = {
        'mssql': MSSQL_URI
    }

    # 關閉 SQLAlchemy 的事件通知系統，以節省資源
    SQLALCHEMY_TRACK_MODIFICATIONS = False
