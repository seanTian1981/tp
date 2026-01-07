#!/usr/bin/env python3
"""
验证码识别测试脚本
用于测试 CAPTCHA 识别功能
"""

import os
import sys
from PIL import Image
from captcha_recognizer import CaptchaRecognizer
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)


def test_with_image(image_path, tesseract_path=None):
    """测试识别单张验证码图片"""
    print(f"\n{'='*60}")
    print(f"测试图片: {image_path}")
    print(f"{'='*60}")

    if not os.path.exists(image_path):
        print(f"✗ 图片不存在: {image_path}")
        return False

    try:
        # 创建识别器
        recognizer = CaptchaRecognizer(tesseract_path=tesseract_path)

        # 打开图片
        img = Image.open(image_path)
        print(f"图片尺寸: {img.size}")
        print(f"图片模式: {img.mode}")

        # 直接识别（不预处理）
        print("\n--- 方法1: 直接识别 ---")
        result1 = recognizer.recognize(image_path=image_path, preprocess=False)
        print(f"识别结果: {result1}")

        # 预处理后识别
        print("\n--- 方法2: 预处理后识别 ---")
        result2 = recognizer.recognize(image_path=image_path, preprocess=True)
        print(f"识别结果: {result2}")

        # 多种方法尝试
        print("\n--- 方法3: 多种方法尝试 ---")
        result3 = recognizer.recognize_with_fallback(image_path=image_path)
        print(f"识别结果: {result3}")

        # 总结
        print(f"\n{'='*60}")
        print("结果总结:")
        print(f"  直接识别: {result1 or '失败'}")
        print(f"  预处理识别: {result2 or '失败'}")
        print(f"  多方法尝试: {result3 or '失败'}")
        print(f"{'='*60}")

        return True

    except Exception as e:
        print(f"✗ 测试失败: {str(e)}")
        import traceback
        traceback.print_exc()
        return False


def create_sample_captcha(output_path="sample_captcha.png"):
    """创建一个简单的示例验证码用于测试"""
    try:
        from PIL import ImageDraw, ImageFont

        # 创建图片
        img = Image.new('RGB', (200, 50), color='white')
        draw = ImageDraw.Draw(img)

        # 尝试使用系统字体
        try:
            font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 36)
        except:
            font = ImageFont.load_default()

        # 绘制文字（模拟验证码）
        text = "ABCD"
        draw.text((50, 5), text, fill='black', font=font)

        # 添加一些噪点
        import random
        for _ in range(50):
            x = random.randint(0, 200)
            y = random.randint(0, 50)
            draw.point((x, y), fill='gray')

        # 保存
        img.save(output_path)
        print(f"✓ 已创建示例验证码: {output_path}")
        return True

    except Exception as e:
        print(f"✗ 创建示例验证码失败: {str(e)}")
        return False


def main():
    """主函数"""
    print("\n" + "="*60)
    print("验证码识别测试工具")
    print("="*60)

    # 检查命令行参数
    if len(sys.argv) > 1:
        image_path = sys.argv[1]
        tesseract_path = sys.argv[2] if len(sys.argv) > 2 else None
        test_with_image(image_path, tesseract_path)
    else:
        print("\n用法:")
        print("  python test_captcha.py <验证码图片路径> [Tesseract路径]")
        print("\n示例:")
        print("  python test_captcha.py captcha.png")
        print("  python test_captcha.py captcha.png /usr/bin/tesseract")

        # 询问是否创建示例
        print("\n是否创建并测试示例验证码？(y/n): ", end='')
        response = input().lower()

        if response == 'y':
            sample_path = "sample_captcha.png"
            if create_sample_captcha(sample_path):
                test_with_image(sample_path)

    print()


if __name__ == "__main__":
    main()
