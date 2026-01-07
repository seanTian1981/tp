# 项目结构说明

## 文件组织

```
.
├── main.py                    # 主程序 - GUI界面和主逻辑
├── web_automation.py          # 网页自动化模块 - Selenium操作
├── captcha_recognizer.py      # 验证码识别模块 - OCR处理
├── config.py                  # 配置文件 - 参数设置
├── requirements.txt           # Python依赖列表
├── setup_check.py            # 环境检查脚本
├── test_captcha.py           # 验证码测试脚本
├── .gitignore                # Git忽略文件
├── README.md                 # 项目说明文档
├── QUICKSTART.md             # 快速开始指南
├── USAGE_GUIDE.md            # 详细使用指南
└── PROJECT_STRUCTURE.md      # 本文件 - 项目结构说明
```

## 模块说明

### 1. main.py - 主程序

**功能:**
- 提供图形化用户界面（GUI）
- 协调各模块之间的交互
- 处理用户操作和事件

**主要类:**
- `AutoLikeApp`: 主应用程序类

**关键方法:**
- `start_browser()`: 启动浏览器
- `auto_like()`: 执行自动点赞
- `stop_operation()`: 停止操作
- `close_browser()`: 关闭浏览器

### 2. web_automation.py - 网页自动化

**功能:**
- 使用 Selenium 控制浏览器
- 访问目标网页
- 查找和点击元素
- 处理验证码输入

**主要类:**
- `WebAutomation`: 网页自动化操作类

**关键方法:**
- `navigate_to_url()`: 导航到指定URL
- `find_like_button()`: 查找点赞按钮
- `click_element()`: 点击元素
- `is_captcha_present()`: 检测验证码
- `get_captcha_image()`: 获取验证码图片
- `input_captcha()`: 输入验证码

### 3. captcha_recognizer.py - 验证码识别

**功能:**
- 使用 Tesseract OCR 识别验证码
- 图像预处理提高识别率
- 多种识别策略

**主要类:**
- `CaptchaRecognizer`: 验证码识别器

**关键方法:**
- `preprocess_image()`: 预处理图像
- `recognize()`: 识别验证码
- `recognize_with_fallback()`: 多方法尝试识别

### 4. config.py - 配置文件

**功能:**
- 集中管理所有配置参数
- 方便用户自定义

**主要配置项:**
- `TARGET_URL`: 目标网址
- `TARGET_NAME`: 目标姓名
- `MAX_RETRIES`: 最大重试次数
- `WAIT_TIME`: 等待时间
- `TESSERACT_PATH`: Tesseract路径
- `HEADLESS`: 是否无头模式

### 5. setup_check.py - 环境检查

**功能:**
- 检查 Python 版本
- 检查所有依赖包
- 检查 Tesseract 和 Chrome
- 生成配置文件

**使用:**
```bash
python setup_check.py
```

### 6. test_captcha.py - 验证码测试

**功能:**
- 测试验证码识别功能
- 支持单张图片测试
- 创建示例验证码

**使用:**
```bash
# 测试指定图片
python test_captcha.py captcha.png

# 测试示例验证码
python test_captcha.py
```

## 技术栈

### 核心技术

- **Python 3.8+**: 主要编程语言
- **Tkinter**: GUI 框架（Python 内置）
- **Selenium**: 浏览器自动化
- **Tesseract OCR**: 验证码识别

### 主要依赖

- **selenium**: Web 浏览器自动化
- **webdriver-manager**: 自动管理 ChromeDriver
- **Pillow (PIL)**: 图像处理
- **pytesseract**: Tesseract OCR 的 Python 接口
- **opencv-python (cv2)**: 计算机视觉和图像处理
- **numpy**: 数值计算
- **pyperclip**: 剪贴板操作

## 工作流程

```
用户操作 → GUI (main.py)
           ↓
    WebAutomation (web_automation.py)
           ↓
    浏览器 (Chrome via Selenium)
           ↓
    遇到验证码 → CaptchaRecognizer (captcha_recognizer.py)
           ↓
    Tesseract OCR 识别
           ↓
    继续执行 → 完成点赞
```

## 扩展和定制

### 修改目标网址/姓名

编辑 `config.py`:
```python
TARGET_URL = "https://your-target-url.com"
TARGET_NAME = "目标姓名"
```

### 添加新的验证码识别策略

在 `captcha_recognizer.py` 中扩展 `CaptchaRecognizer` 类

### 自定义查找策略

在 `web_automation.py` 的 `find_like_button()` 方法中添加新的 XPath 选择器

### 修改 GUI 布局

在 `main.py` 的 `create_widgets()` 方法中修改界面元素

## 依赖关系

```
main.py
  ├── web_automation.py
  │   └── selenium, webdriver_manager
  └── captcha_recognizer.py
      ├── pytesseract
      ├── Pillow
      ├── opencv-python
      └── numpy
```

## 最佳实践

1. **代码组织**: 按功能模块分离，保持清晰的职责划分
2. **错误处理**: 所有外部调用都有 try-except 保护
3. **日志记录**: 使用 logging 模块记录详细操作日志
4. **配置分离**: 所有可配置参数集中管理
5. **线程安全**: GUI 操作和后台操作分离，避免界面卡顿

## 测试策略

- **单元测试**: 各模块可以独立测试
- **集成测试**: 通过 setup_check.py 验证环境
- **手动测试**: 使用 test_captcha.py 测试验证码识别
- **用户测试**: 通过 GUI 进行完整流程测试

## 性能优化建议

1. **复用浏览器实例**: 避免频繁启动/关闭浏览器
2. **合理设置等待时间**: 平衡响应速度和稳定性
3. **缓存验证码识别结果**: 避免重复识别
4. **使用无头模式**: 节省系统资源

## 安全注意事项

1. **验证码识别**: 识别结果需人工确认，避免错误操作
2. **操作频率**: 设置合理的等待时间，避免被识别为机器人
3. **敏感信息**: 不要在代码中硬编码密码等敏感信息
4. **用户协议**: 遵守目标网站的使用条款

## 维护和更新

### 版本更新建议

- 更新 Selenium 和 ChromeDriver 到最新版本
- 更新 Tesseract 到最新版本
- 定期检查依赖库的安全更新

### 问题反馈

如遇到问题，请提供:
- Python 和依赖版本
- 操作系统版本
- 错误日志
- 截图（如果相关）
