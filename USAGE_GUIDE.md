# 使用指南 - 尚鹤翔自动点赞工具

## 快速开始

### 1. 环境检查

在首次使用前，运行环境检查脚本：

```bash
python setup_check.py
```

该脚本会检查：
- Python 版本（需要 3.8+）
- 所有必需的 Python 包
- Tesseract OCR 安装情况
- Chrome 浏览器安装情况

### 2. 安装依赖

如果环境检查提示缺少依赖，请安装：

```bash
pip install -r requirements.txt
```

### 3. 安装 Tesseract OCR

**Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install tesseract-ocr tesseract-ocr-chi-sim
```

**macOS:**
```bash
brew install tesseract tesseract-lang
```

**Windows:**
1. 下载 Tesseract 安装程序：https://github.com/UB-Mannheim/tesseract/wiki
2. 运行安装程序并完成安装
3. 记住安装路径（通常是 `C:\Program Files\Tesseract-OCR\tesseract.exe`）

### 4. 配置程序

编辑 `config.py` 文件，根据需要修改配置：

```python
# 基本配置
TARGET_URL = "https://program.hljtv.com/my/gdljtp"  # 目标网址
TARGET_NAME = "尚鹤翔"  # 目标姓名

# 如果 Tesseract 不在系统 PATH 中，设置完整路径
TESSERACT_PATH = r"C:\Program Files\Tesseract-OCR\tesseract.exe"  # Windows 示例
# TESSERACT_PATH = "/usr/bin/tesseract"  # Linux 示例
# TESSERACT_PATH = "/usr/local/bin/tesseract"  # macOS 示例
```

### 5. 运行程序

```bash
python main.py
```

## 使用界面

程序启动后，您会看到一个图形化界面：

### 配置选项区域

1. **目标网址**: 要访问的网页地址
2. **目标姓名**: 需要点赞的用户姓名（默认为"尚鹤翔"）
3. **最大重试次数**: 查找和点击失败时的重试次数（1-10）
4. **等待时间(秒)**: 每次操作之间的间隔时间
5. **Tesseract路径**: OCR引擎的路径（如果在 PATH 中可以留空）
6. **无头模式**: 勾选后浏览器将在后台运行，不显示窗口

### 操作按钮区域

1. **启动浏览器**: 打开 Chrome 浏览器并访问目标网址
2. **执行点赞**: 自动执行点赞操作
3. **停止**: 停止当前正在进行的操作
4. **关闭浏览器**: 关闭浏览器

### 操作日志区域

显示详细的操作日志，包括：
- 操作步骤
- 成功/失败信息
- 验证码识别结果
- 错误信息

## 使用流程

### 推荐流程

1. **启动浏览器**
   - 点击"启动浏览器"按钮
   - 浏览器将打开并访问目标网址
   - 首次使用可能需要手动登录

2. **配置参数**（可选）
   - 根据需要修改目标姓名、重试次数等参数

3. **执行点赞**
   - 点击"执行点赞"按钮
   - 程序会自动查找"尚鹤翔"
   - 如果找到，自动点击点赞按钮
   - 如果遇到验证码，会自动识别并填写

4. **观察日志**
   - 在日志区域查看操作进度和结果

5. **完成操作**
   - 成功后会弹出提示框
   - 点击"关闭浏览器"关闭浏览器窗口

## 常见问题解决

### 问题1: 找不到"尚鹤翔"

**可能原因:**
- 页面未完全加载
- 姓名格式不一致
- 需要滚动页面

**解决方案:**
- 增加等待时间
- 检查目标姓名是否与网页显示完全一致
- 增加重试次数，程序会自动滚动页面查找

### 问题2: 验证码识别失败

**可能原因:**
- 验证码图片过于模糊
- Tesseract 语言包未安装
- 图像预处理不适用当前验证码样式

**解决方案:**
- 手动输入验证码：在浏览器窗口中手动输入后点击确定
- 安装中文语言包：
  - Linux: `sudo apt-get install tesseract-ocr-chi-sim`
  - macOS: `brew install tesseract-lang`
- 调整图像预处理参数（需要修改代码）

### 问题3: Chrome 浏览器无法启动

**可能原因:**
- Chrome 未安装
- ChromeDriver 版本不匹配

**解决方案:**
- 安装 Chrome 浏览器
- 程序会自动下载匹配的 ChromeDriver
- 如果自动下载失败，可以手动下载并指定路径

### 问题4: Tesseract 未找到

**可能原因:**
- Tesseract 未安装
- 未在 PATH 中
- 路径配置错误

**解决方案:**
- 安装 Tesseract（见上文）
- 在界面中点击"浏览"选择 Tesseract 可执行文件
- 或在 config.py 中正确配置 TESSERACT_PATH

## 高级使用

### 自定义目标

如果需要为其他用户点赞：

1. 在界面中修改"目标姓名"
2. 或在 config.py 中修改 `TARGET_NAME`

### 批量操作

可以通过修改代码实现批量点赞，或重复执行点赞操作：

1. 完成一次点赞后
2. 修改目标姓名
3. 再次点击"执行点赞"

### 调试模式

如果遇到问题：

1. 取消勾选"无头模式"，可以看到浏览器操作过程
2. 查看详细日志
3. 可以截图保存当前页面进行分析

## 注意事项

1. **合法使用**: 请遵守目标网站的使用条款和服务协议
2. **操作频率**: 建议设置合理的等待时间，避免过于频繁的操作
3. **手动验证**: 验证码识别并非100%准确，建议人工确认
4. **网络问题**: 确保网络连接稳定
5. **页面更新**: 如果目标网站更新页面结构，可能需要调整代码

## 故障排除

### 检查依赖

运行环境检查脚本：
```bash
python setup_check.py
```

### 查看详细日志

程序会在控制台输出详细日志，如果遇到问题，请查看日志信息。

### 手动测试

可以单独测试各个模块：

```bash
# 测试网页自动化
python web_automation.py https://program.hljtv.com/my/gdljtp

# 测试验证码识别
python captcha_recognizer.py <验证码图片路径>
```

## 技术支持

如果遇到无法解决的问题：

1. 检查本文档的"常见问题解决"部分
2. 查看操作日志获取详细信息
3. 确保所有依赖已正确安装
4. 尝试在非无头模式下运行，观察浏览器操作

## 更新日志

### v1.0.0
- 初始版本发布
- 支持自动点赞功能
- 集成验证码识别
- 可视化操作界面
