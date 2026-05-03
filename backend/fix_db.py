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
        cursor.execute("ALTER TABLE favorites DROP COLUMN hotels_id")
        print("已删除 hotels_id 字段")
    except:
        print("hotels_id 字段不存在")
    
    conn.commit()
    print("数据库表结构已修复")
    
except Exception as e:
    print(f"Error: {e}")
finally:
    if conn:
        conn.close()