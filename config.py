"""配置文件 - 尚鹤翔自动点赞工具"""

# 目标配置
TARGET_URL = "https://program.hljtv.com/my/gdljtp"
TARGET_NAME = "尚鹤翔"

# 操作配置
MAX_RETRIES = 3  # 最大重试次数
WAIT_TIME = 2.0  # 每次操作之间的等待时间（秒）

# 浏览器配置
HEADLESS = False  # 是否使用无头模式
WINDOW_SIZE = "1920,1080"  # 浏览器窗口大小

# Tesseract OCR 配置
TESSERACT_PATH = None  # Tesseract 可执行文件路径，None 表示使用系统 PATH
# Windows 示例: r"C:\Program Files\Tesseract-OCR\tesseract.exe"
# Linux 示例: "/usr/bin/tesseract"
# macOS 示例: "/usr/local/bin/tesseract"

# 验证码配置
CAPTCHA_PREPROCESS = True  # 是否对验证码图像进行预处理
CAPTCHA_FALLBACK = True  # 是否使用多种方法尝试识别验证码
CAPTCHA_TIMEOUT = 10  # 验证码识别超时时间（秒）

# 日志配置
LOG_LEVEL = "INFO"  # 日志级别: DEBUG, INFO, WARNING, ERROR
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

# 用户代理
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
