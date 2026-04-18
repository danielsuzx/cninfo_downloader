import os

# 报告下载根目录
DOWNLOAD_DIR = r"D:\Downloads"

# 巨潮资讯网基础接口
BASE_URL = "http://www.cninfo.com.cn/new"

# 静态资源（PDF）基础路径
STATIC_URL = "http://static.cninfo.com.cn/"

# 确保目录存在
if not os.path.exists(DOWNLOAD_DIR):
    try:
        os.makedirs(DOWNLOAD_DIR)
    except Exception:
        # 如果 D 盘不可写，退而求其次在本地创建
        DOWNLOAD_DIR = os.path.join(os.getcwd(), "downloads")
        if not os.path.exists(DOWNLOAD_DIR):
            os.makedirs(DOWNLOAD_DIR)
