import httpx
from typing import Optional
from src.models import StockInfo, Announcement
from src.config import BASE_URL
from loguru import logger

async def search_latest_report(stock: StockInfo) -> Optional[Announcement]:
    """
    搜索公司最新的年报或半年报，排除摘要
    """
    url = f"{BASE_URL}/hisAnnouncement/query"
    
    # 构造查询负载
    payload = {
        "pageNum": 1,
        "pageSize": 30,
        "column": "szse", # 巨潮综合查询通常使用 szse
        "tabName": "fulltext",
        "plate": "",
        "stock": f"{stock.code},{stock.orgId}",
        "searchkey": "",
        "secid": "",
        # category_ndbg_szsh: 年报, category_bndbg_szsh: 半年报
        "category": "category_ndbg_szsh;category_bndbg_szsh;",
        "trade": "",
        "seDate": "",
        "sortName": "pubdate",
        "sortType": "desc",
        "isStock": "true"
    }
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36",
        "Referer": "http://www.cninfo.com.cn/new/commonUrl/pageOfSearch?url=disclosure/fulltext/query/plate"
    }

    try:
        async with httpx.AsyncClient(headers=headers) as client:
            resp = await client.post(url, data=payload)
            resp.raise_for_status()
            data = resp.json()
            announcements = data.get("announcements", [])
            
            if not announcements:
                logger.warning(f"未检索到 {stock.name} 的任何报告")
                return None
            
            # 过滤逻辑：
            # 1. 标题包含“年度报告”或“半年度报告”
            # 2. 标题严禁包含“摘要”
            for ann_data in announcements:
                title = ann_data.get("announcementTitle", "")
                if ("年度报告" in title or "半年度报告" in title) and "摘要" not in title:
                    logger.info(f"匹配到最新报告: {title}")
                    return Announcement(**ann_data)
                    
    except Exception as e:
        logger.error(f"检索公告列表失败: {e}")
        
    return None
