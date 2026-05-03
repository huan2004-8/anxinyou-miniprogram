from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
import models, schemas, crud
from database import SessionLocal, engine
from models import Hotel  # 导入 Hotel 模型类

app = FastAPI()

# 创建表（如果不存在）
models.Base.metadata.create_all(bind=engine)

# 数据库连接
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# 根路由，返回简单的欢迎信息
@app.get("/")
def root():
    return {"message": "欢迎使用酒店API，请访问 /api/hotels 或 /docs"}

# 真正的酒店接口，返回酒店列表
@app.get("/api/hotels", response_model=list[schemas.HotelOut])
def get_hotels(db: Session = Depends(get_db)):
    try:
        return crud.get_hotels(db)
    except Exception as e:
        return {"error": str(e)}

# 旧的 /hotels 路由已经去除，因为 /api/hotels 已经做了同样的功能
# 如果要保留的话，可以按需加上其他功能
