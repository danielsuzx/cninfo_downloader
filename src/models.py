from pydantic import BaseModel
from typing import Optional

class StockInfo(BaseModel):
    """上市公司基本信息"""
    code: str
    name: str
    orgId: str

class Announcement(BaseModel):
    """公告元数据"""
    announcementId: str
    announcementTitle: str
    announcementTime: int
    adjunctUrl: str
    secCode: str
    secName: str

    @property
    def download_url(self) -> str:
        """PDF 下载地址"""
        return f"http://static.cninfo.com.cn/{self.adjunctUrl}"
