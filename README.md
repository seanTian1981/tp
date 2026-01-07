# 尚鹤翔自动点赞工具

这是一个基于Python的可视化程序，用于在指定网页上自动为尚鹤翔点赞。

## 功能特点

- 🎯 自动定位并选择"尚鹤翔"
- 🔐 CAPTCHA验证码识别
- 🖥️ 可视化操作界面
- ⚙️ 可配置的参数设置
- 📝 详细的操作日志

## 安装说明

### 1. 环境要求

- Python 3.8 或更高版本
- Google Chrome 浏览器
- Tesseract OCR 引擎

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 安装 Tesseract OCR

**Ubuntu/Debian:**
```bash
sudo apt-get install tesseract-ocr tesseract-ocr-chi-sim
```

**macOS:**
```bash
brew install tesseract tesseract-lang
```

**Windows:**
下载并安装 Tesseract from: https://github.com/UB-Mannheim/tesseract/wiki

### 4. 配置 Tesseract 路径

如果 Tesseract 不在系统 PATH 中，需要在程序中配置其路径。

## 使用方法

### 启动程序

```bash
python main.py
```

### 操作步骤

1. 在界面中点击"启动浏览器"按钮
2. 浏览器将自动打开目标网页
3. 等待页面加载完成
4. 程序会自动寻找"尚鹤翔"并点击点赞
5. 如果遇到验证码，会自动识别并填写
6. 点击"执行点赞"开始自动操作
7. 观察日志输出确认操作结果

## 配置选项

程序支持以下配置：

- **目标姓名**: 需要点赞的姓名（默认: 尚鹤翔）
- **最大重试次数**: 操作失败时的重试次数
- **等待时间**: 每次操作之间的等待时间
- **Tesseract路径**: OCR引擎路径（如不在PATH中）

## 注意事项

1. 首次使用可能需要手动登录
2. 验证码识别率可能因网站而异，建议手动校验
3. 请遵守目标网站的使用条款
4. 建议合理设置操作频率，避免被识别为刷票

## 项目结构

```
.
├── main.py                 # 主程序
├── captcha_recognizer.py   # 验证码识别模块
├── web_automation.py       # 网页自动化模块
├── requirements.txt        # 依赖列表
└── README.md              # 说明文档
```

## 常见问题

### Q: 验证码识别失败怎么办？
A: 可以手动识别后输入，或者调整图像预处理参数。

### Q: 找不到"尚鹤翔"怎么办？
A: 可以在界面中修改目标姓名，或检查页面是否正确加载。

### Q: Chrome浏览器自动启动失败？
A: 确保已安装Chrome浏览器，或手动指定ChromeDriver路径。

## 技术栈

- **GUI框架**: Tkinter
- **浏览器自动化**: Selenium
- **验证码识别**: Tesseract OCR + OpenCV
- **图像处理**: Pillow, OpenCV

## 许可证

MIT License

## 免责声明

本工具仅供学习和研究使用，请勿用于商业用途或违反目标网站的服务条款。使用者需自行承担使用本工具产生的一切后果。
