#!/usr/bin/env python3
"""
环境检查脚本 - 检查所有必需的依赖和工具是否已正确安装
"""

import sys
import os
import subprocess
import logging

logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger(__name__)


def check_python_version():
    """检查 Python 版本"""
    print("=" * 60)
    print("检查 Python 版本...")
    print("=" * 60)

    version = sys.version_info
    if version.major == 3 and version.minor >= 8:
        logger.info(f"✓ Python 版本: {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        logger.error(f"✗ Python 版本过低: {version.major}.{version.minor}.{version.micro}")
        logger.error("  需要 Python 3.8 或更高版本")
        return False


def check_package(package_name, import_name=None):
    """检查 Python 包是否已安装"""
    if import_name is None:
        import_name = package_name.replace('-', '_').split('[')[0]

    try:
        __import__(import_name)
        logger.info(f"✓ {package_name} 已安装")
        return True
    except ImportError:
        logger.error(f"✗ {package_name} 未安装")
        return False


def check_pip_packages():
    """检查所有必需的 Python 包"""
    print("\n" + "=" * 60)
    print("检查 Python 包...")
    print("=" * 60)

    packages = [
        ("selenium", "selenium"),
        ("webdriver-manager", "webdriver_manager"),
        ("Pillow", "PIL"),
        ("pytesseract", "pytesseract"),
        ("opencv-python", "cv2"),
        ("numpy", "numpy"),
        ("pyperclip", "pyperclip"),
    ]

    results = []
    for package, import_name in packages:
        results.append(check_package(package, import_name))

    return all(results)


def check_tesseract():
    """检查 Tesseract OCR 是否已安装"""
    print("\n" + "=" * 60)
    print("检查 Tesseract OCR...")
    print("=" * 60)

    # 尝试在 PATH 中查找 tesseract
    tesseract_paths = [
        "tesseract",  # Linux/macOS
        "tesseract.exe",  # Windows
    ]

    tesseract_found = False
    tesseract_path = None

    # 检查系统 PATH
    for cmd in tesseract_paths:
        try:
            result = subprocess.run([cmd, "--version"],
                                    capture_output=True,
                                    text=True,
                                    timeout=5)
            if result.returncode == 0:
                tesseract_found = True
                version_line = result.stdout.split('\n')[0]
                logger.info(f"✓ Tesseract 已安装")
                logger.info(f"  版本: {version_line}")
                tesseract_path = subprocess.run(["which", "tesseract"],
                                               capture_output=True,
                                               text=True).stdout.strip()
                if tesseract_path:
                    logger.info(f"  路径: {tesseract_path}")
                break
        except (subprocess.CalledProcessError, FileNotFoundError, subprocess.TimeoutExpired):
            continue

    if not tesseract_found:
        logger.error("✗ Tesseract 未安装")
        logger.error("  Ubuntu/Debian: sudo apt-get install tesseract-ocr tesseract-ocr-chi-sim")
        logger.error("  macOS: brew install tesseract tesseract-lang")
        logger.error("  Windows: 从 https://github.com/UB-Mannheim/tesseract/wiki 下载安装")

        # 检查常见安装路径
        logger.info("\n  检查常见安装路径...")
        common_paths = {
            "Windows": [
                r"C:\Program Files\Tesseract-OCR\tesseract.exe",
                r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe",
            ],
            "Darwin": ["/usr/local/bin/tesseract", "/opt/homebrew/bin/tesseract"],
            "Linux": ["/usr/bin/tesseract", "/usr/local/bin/tesseract"],
        }

        system = os.uname().sysname if hasattr(os, 'uname') else "Unknown"

        if system in common_paths:
            for path in common_paths[system]:
                if os.path.exists(path):
                    logger.info(f"  ✓ 在常见路径找到: {path}")
                    tesseract_path = path
                    tesseract_found = True
                    break

    return tesseract_found, tesseract_path


def check_chrome():
    """检查 Chrome 浏览器是否已安装"""
    print("\n" + "=" * 60)
    print("检查 Chrome 浏览器...")
    print("=" * 60)

    chrome_paths = {
        "Windows": [
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        ],
        "Darwin": ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"],
        "Linux": [
            "/usr/bin/google-chrome",
            "/usr/bin/chrome",
            "/usr/bin/chromium-browser",
        ],
    }

    system = os.uname().sysname if hasattr(os, 'uname') else "Unknown"

    if system in chrome_paths:
        for path in chrome_paths[system]:
            if os.path.exists(path):
                logger.info(f"✓ Chrome 浏览器已安装")
                logger.info(f"  路径: {path}")
                return True, path

    logger.error("✗ 未找到 Chrome 浏览器")
    logger.error("  请从 https://www.google.com/chrome/ 下载安装")
    return False, None


def generate_config(tesseract_path=None):
    """生成配置文件"""
    print("\n" + "=" * 60)
    print("生成配置文件...")
    print("=" * 60)

    try:
        with open('config.py', 'r', encoding='utf-8') as f:
            config_content = f.read()

        # 如果找到 Tesseract，自动更新配置
        if tesseract_path:
            import re
            pattern = r"TESSERACT_PATH = None"
            replacement = f'TESSERACT_PATH = r"{tesseract_path}"'
            config_content = re.sub(pattern, replacement, config_content)

            with open('config.py', 'w', encoding='utf-8') as f:
                f.write(config_content)

            logger.info(f"✓ 已更新 Tesseract 路径: {tesseract_path}")
        else:
            logger.info("  未找到 Tesseract，请手动在 config.py 中配置路径")

        logger.info("✓ 配置文件已就绪")
        return True

    except Exception as e:
        logger.error(f"✗ 配置文件错误: {e}")
        return False


def main():
    """主函数"""
    print("\n" + "=" * 60)
    print("尚鹤翔自动点赞工具 - 环境检查")
    print("=" * 60 + "\n")

    # 运行所有检查
    results = []

    results.append(("Python 版本", check_python_version()))
    results.append(("Python 包", check_pip_packages()))

    tesseract_found, tesseract_path = check_tesseract()
    results.append(("Tesseract OCR", tesseract_found))

    chrome_found, _ = check_chrome()
    results.append(("Chrome 浏览器", chrome_found))

    # 生成配置
    if tesseract_found:
        generate_config(tesseract_path)

    # 总结
    print("\n" + "=" * 60)
    print("检查结果总结")
    print("=" * 60)

    all_passed = all(result[1] for result in results)

    for name, passed in results:
        status = "✓ 通过" if passed else "✗ 失败"
        print(f"{name}: {status}")

    print("=" * 60)

    if all_passed:
        print("\n✓ 所有检查通过！您可以运行程序了。")
        print("\n启动命令:")
        print("  python main.py")
    else:
        print("\n✗ 部分检查未通过，请根据上述提示安装缺失的依赖。")
        print("\n安装 Python 包:")
        print("  pip install -r requirements.txt")
        sys.exit(1)


if __name__ == "__main__":
    main()
