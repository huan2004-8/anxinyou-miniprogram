from sqlalchemy import Column, Integer, String, Float, Boolean, Text, DateTime, Index
from sqlalchemy.sql import func
from database import Base

class Hotel(Base):
    __tablename__ = "hotels"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255))
    city = Column(String(100))
    address = Column(String(255))
    price_per_night = Column(Float)  # 使用 Float 类型，支持价格的小数部分
    phone = Column(String(50))
    rating = Column(Float)  # 假设评分是小数，如 4.5
    elderly_friendly = Column(Boolean)  # 是否老人友好，用 True/False
    facilities = Column(Text)  # 设施描述可能较长，用 Text 类型
    images = Column(Text)  # 可能存 JSON 或逗号分隔的 URL，先简单用 Text
    description = Column(Text)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, onupdate=func.now())  # 更新时间戳

    # 添加索引
    __table_args__ = (
        Index('idx_hotels_city', 'city'),  # 例如添加 city 字段的索引
    )

