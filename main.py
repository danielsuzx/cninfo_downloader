import asyncio
import sys
from loguru import logger
from src.mapper import get_stock_info
from src.searcher import search_latest_report
from src.downloader import download_pdf

async def process_download(company_name: str):
    """单体处理流程"""
    logger.info(f">>> 开始处理任务: {company_name}")
    
    # 1. 映射身份
    stock = await get_stock_info(company_name)
    if not stock:
        logger.error(f"无法定位公司 '{company_name}'，请检查名称是否准确。")
        return
    
    # 2. 搜索公告
    report = await search_latest_report(stock)
    if not report:
        logger.warning(f"公司 {company_name} 近期无符合条件的年报/半年报（已自动查重并过滤摘要）。")
        return
    
    # 3. 执行下载
    await download_pdf(report)
    logger.info(f"<<< 任务完成: {company_name}\n")

async def main():
    if len(sys.argv) < 2:
        print("="*40)
        print("巨潮资讯网报告自动化下载器 (CNINFO Engine)")
        print("Usage: python main.py <公司名称1> [公司名称2] ...")
        print("="*40)
        return

    companies = sys.argv[1:]
    
    # 顺序处理以降低被封频率
    for company in companies:
        await process_download(company)
        await asyncio.sleep(1) # 任务间延迟

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.warning("用户终止了程序。")
    except Exception as e:
        logger.critical(f"系统因未处理的异常崩溃: {e}")
