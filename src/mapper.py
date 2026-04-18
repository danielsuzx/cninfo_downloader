import httpx
from typing import Optional
from src.models import StockInfo
from src.config import BASE_URL
from loguru import logger

async def get_stock_info(name: str) -> Optional[StockInfo]:
    """
    通过模糊检索获取公司的股票代码和 orgId
    """
    url = f"{BASE_URL}/information/topSearch/query"
    # 模拟浏览器行为
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36",
        "Referer": "http://www.cninfo.com.cn/new/index"
    }
    params = {"keyWord": name, "maxNum": 10}
    
    try:
        async with httpx.AsyncClient(headers=headers) as client:
            resp = await client.post(url, data=params)
            resp.raise_for_status()
            data = resp.json()
            
            # 优先匹配 A 股，且名称包含关键字
            for item in data:
                # 'zwjc' 是中文简称, 'zcjc' 是证券简称
                if item.get('category') == 'A股' and (name in item.get('zwjc', '') or name in item.get('zcjc', '')):
                    logger.info(f"成功匹配公司: {item['zwjc']} ({item['code']})")
                    return StockInfo(
                        code=item['code'],
                        name=item['zwjc'],
                        orgId=item['orgId']
                    )
    except Exception as e:
        logger.error(f"检索公司信息失败: {e}")
        
    return None
