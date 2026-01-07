# 快速开始 - 尚鹤翔自动点赞工具

## 最简步骤

### 1. 安装 Python 依赖

```bash
pip install -r requirements.txt
```

### 2. 安装 Tesseract OCR

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install tesseract-ocr tesseract-ocr-chi-sim
```

**macOS:**
```bash
brew install tesseract tesseract-lang
```

**Windows:**
下载并安装: https://github.com/UB-Mannheim/tesseract/wiki

### 3. 运行环境检查

```bash
python setup_check.py
```

确保所有检查都通过。

### 4. 启动程序

```bash
python main.py
```

### 5. 使用程序

1. 点击"启动浏览器"
2. 如果需要，在浏览器中手动登录
3. 点击"执行点赞"
4. 等待完成

## 详细说明

请参考 [USAGE_GUIDE.md](USAGE_GUIDE.md) 获取更详细的使用说明。

## 常见问题

### Q: 提示找不到 Tesseract？

A: 在程序界面的"Tesseract路径"中手动选择 tesseract 可执行文件。

### Q: 验证码识别不准？

A: 可以在浏览器中手动输入验证码，然后继续操作。

### Q: 找不到"尚鹤翔"？

A: 确保页面已完全加载，可以在配置中增加等待时间和重试次数。

## 获取帮助

如遇问题，请查看 [USAGE_GUIDE.md](USAGE_GUIDE.md) 的故障排除部分。
