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
        cursor.execute("ALTER TABLE favorites ADD favorite_type VARCHAR(20) NOT NULL DEFAULT 'hotel'")
        print("Added favorite_type column")
    except:
        print("favorite_type column already exists")
    
    try:
        cursor.execute("ALTER TABLE favorites ADD favorite_id INT NOT NULL DEFAULT 0")
        print("Added favorite_id column")
    except:
        print("favorite_id column already exists")
    
    conn.commit()
    print("Table updated successfully")
    
except Exception as e:
    print(f"Error: {e}")
finally:
    if conn:
        conn.close()