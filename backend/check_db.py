import pymysql

try:
    conn = pymysql.connect(
        host='localhost',
        user='root',
        password='root',
        database='anxinyou'
    )
    cursor = conn.cursor()
    
    cursor.execute("DESCRIBE favorites")
    columns = cursor.fetchall()
    
    print("当前 favorites 表结构:")
    print("-" * 60)
    print(f"{'字段名':<15} {'类型':<20} {'是否为空':<10} {'键':<10}")
    print("-" * 60)
    for col in columns:
        print(f"{col[0]:<15} {col[1]:<20} {col[2]:<10} {col[3]:<10}")
    
except Exception as e:
    print(f"Error: {e}")
finally:
    if conn:
        conn.close()