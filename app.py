import os
from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy
from config import Config

# 初始化 Flask 應用
app = Flask(__name__)
app.config.from_object(Config)

# 初始化 SQLAlchemy
db = SQLAlchemy(app)

# --- 資料庫模型定義 ---

class MariaDBItem(db.Model):
    """對應 MariaDB 中的資料表"""
    __tablename__ = 'items_maria'
    __bind_key__ = 'mariadb'  # 指定這個模型要綁定的資料庫
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), unique=True, nullable=False)

    def to_dict(self):
        return {'id': self.id, 'name': self.name}

class MSSQLItem(db.Model):
    """對應 MS SQL Server 中的資料表"""
    __tablename__ = 'items_mssql'
    # 指定這個模型要綁定的資料庫
    __bind_key__ = 'mssql'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), unique=True, nullable=False)

    def to_dict(self):
        return {'id': self.id, 'name': self.name}

# --- API 路由定義 ---

@app.route('/')
def index():
    return jsonify({"message": "API is running. Use specific endpoints to interact with databases."})

# --- MariaDB 操作 ---

@app.route('/mariadb/items', methods=['GET'])
def get_mariadb_items():
    """從 MariaDB 獲取所有項目"""
    items = MariaDBItem.query.all()
    return jsonify([item.to_dict() for item in items])

@app.route('/mariadb/items', methods=['POST'])
def add_mariadb_item():
    """向 MariaDB 新增一個項目"""
    data = request.get_json()
    if not data or 'name' not in data:
        return jsonify({'error': 'Missing name in request body'}), 400
    
    if MariaDBItem.query.filter_by(name=data['name']).first():
        return jsonify({'error': f"Item with name '{data['name']}' already exists."}), 409

    new_item = MariaDBItem(name=data['name'])
    db.session.add(new_item)
    db.session.commit()
    return jsonify(new_item.to_dict()), 201

# --- MS SQL Server 操作 ---

@app.route('/mssql/items', methods=['GET'])
def get_mssql_items():
    """從 MS SQL Server 獲取所有項目"""
    # 使用 using_bind 指定要查詢的資料庫
    items = db.session.execute(db.select(MSSQLItem)).scalars().all()
    return jsonify([item.to_dict() for item in items])

@app.route('/mssql/items', methods=['POST'])
def add_mssql_item():
    """向 MS SQL Server 新增一個項目"""
    data = request.get_json()
    if not data or 'name' not in data:
        return jsonify({'error': 'Missing name in request body'}), 400

    # 檢查名稱是否存在
    existing_item = db.session.execute(
        db.select(MSSQLItem).filter_by(name=data['name'])
    ).scalar_one_or_none()

    if existing_item:
        return jsonify({'error': f"Item with name '{data['name']}' already exists."}), 409

    new_item = MSSQLItem(name=data['name'])
    db.session.add(new_item)
    db.session.commit()
    return jsonify(new_item.to_dict()), 201


# --- 主程式入口 ---

if __name__ == '__main__':
    with app.app_context():
        print("僅初始化 MS SQL Server 資料表...")
        mssql_engine = db.get_engine(bind='mssql')  # v3.0+ 用法
        db.metadata.create_all(bind=mssql_engine)

        print("MS SQL Server 資料表初始化完成。")
    
    app.run(host='0.0.0.0', port=5000, debug=os.getenv('FLASK_DEBUG', 'False').lower() in ['true', '1'])
