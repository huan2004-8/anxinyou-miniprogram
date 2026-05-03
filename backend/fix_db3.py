import pymysql

try:
    conn = pymysql.connect(
        host='localhost',
        user='root',
        password='root',
        database='anxinyou'
    )
    cursor = conn.cursor()
    
    try:
        cursor.execute("ALTER TABLE favorites DROP FOREIGN KEY favorites_ibfk_2")
        print("已删除外键约束 favorites_ibfk_2")
    except:
        print("外键约束 favorites_ibfk_2 不存在")
    
    try:
        cursor.execute("ALTER TABLE favorites DROP COLUMN hotels_id")
        print("已删除 hotels_id 字段")
    except:
        print("hotels_id 字段不存在")
    
    cursor.execute("SHOW INDEX FROM favorites")
    indexes = cursor.fetchall()
    index_names = [idx[2] for idx in indexes]
    
    if 'uk_user_favorite' not in index_names:
        cursor.execute("ALTER TABLE favorites ADD UNIQUE INDEX uk_user_favorite (user_id, favorite_type, favorite_id)")
        print("已添加 uk_user_favorite 索引")
    else:
        print("uk_user_favorite 索引已存在")
    
    conn.commit()
    print("数据库表结构已修复")
    
except Exception as e:
    print(f"Error: {e}")
finally:
    if conn:
        conn.close()