from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class HotelOut(BaseModel):
    id: int
    name: str
    city: str
    address: str
    price_per_night: float          # 修改为 float，支持小数价格
    phone: Optional[str] = None     # 电话是可选字段
    rating: Optional[float] = None  # 评分是可选字段
    elderly_friendly: bool          # 是否老人友好
    facilities: Optional[str] = None  # 设施描述
    images: Optional[str] = None    # 图片 URL 列表
    description: Optional[str] = None  # 酒店描述
    created_at: datetime            # 创建时间
    updated_at: datetime            # 更新时间

    class Config:
        orm_mode = True