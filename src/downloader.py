import httpx
import os
import re
from loguru import logger
from src.models import Announcement
from src.config import DOWNLOAD_DIR

def sanitize_filename(filename: str) -> str:
    """清理文件名中的非法字符"""
    return re.sub(r'[\\/:*?"<>|]', '_', filename)

async def download_pdf(ann: Announcement):
    """
    流式下载 PDF 文件到指定目录
    """
    # 格式：[代码]公司名_标题.pdf
    raw_name = f"[{ann.secCode}]{ann.secName}_{ann.announcementTitle}.pdf"
    file_name = sanitize_filename(raw_name)
    file_path = os.path.join(DOWNLOAD_DIR, file_name)
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36"
    }
    
    try:
        async with httpx.AsyncClient(headers=headers, timeout=120.0, follow_redirects=True) as client:
            logger.info(f"正在建立连接: {ann.download_url}")
            async with client.stream("GET", ann.download_url) as resp:
                resp.raise_for_status()
                
                total = int(resp.headers.get("Content-Length", 0))
                downloaded = 0
                
                with open(file_path, "wb") as f:
                    async for chunk in resp.aiter_bytes(chunk_size=8192):
                        f.write(chunk)
                        downloaded += len(chunk)
                        if total > 0 and downloaded % (1024 * 512) == 0: # 每 512KB 日志一次
                            logger.debug(f"进度: {downloaded/total:.1%}")
                            
        logger.success(f"文件下载成功: {file_path}")
    except Exception as e:
        logger.error(f"下载文件失败: {e}")
        if os.path.exists(file_path):
            os.remove(file_path)
