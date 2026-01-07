import cv2
import numpy as np
import pytesseract
from PIL import Image, ImageEnhance, ImageFilter
import logging

logger = logging.getLogger(__name__)


class CaptchaRecognizer:
    """验证码识别器"""

    def __init__(self, tesseract_path=None):
        """
        初始化验证码识别器

        Args:
            tesseract_path: Tesseract OCR 引擎路径，如果为None则使用系统PATH
        """
        if tesseract_path:
            pytesseract.pytesseract.tesseract_cmd = tesseract_path
            logger.info(f"设置 Tesseract 路径: {tesseract_path}")

    def preprocess_image(self, image):
        """
        预处理图像以提高识别率

        Args:
            image: PIL Image 对象或 numpy 数组

        Returns:
            处理后的图像
        """
        # 转换为 OpenCV 格式
        if isinstance(image, Image.Image):
            cv_image = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
        else:
            cv_image = image.copy()

        # 转换为灰度图
        gray = cv2.cvtColor(cv_image, cv2.COLOR_BGR2GRAY)

        # 去噪
        denoised = cv2.fastNlMeansDenoising(gray, None, 10, 7, 21)

        # 二值化
        _, binary = cv2.threshold(denoised, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

        # 增强对比度
        clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
        enhanced = clahe.apply(binary)

        # 转换回 PIL Image
        return Image.fromarray(enhanced)

    def recognize(self, image_path=None, image=None, preprocess=True):
        """
        识别验证码

        Args:
            image_path: 验证码图片路径
            image: PIL Image 对象或 numpy 数组（与image_path二选一）
            preprocess: 是否进行图像预处理

        Returns:
            识别出的验证码文本
        """
        try:
            # 加载图像
            if image_path:
                img = Image.open(image_path)
            elif image is not None:
                if isinstance(image, np.ndarray):
                    img = Image.fromarray(image)
                else:
                    img = image
            else:
                raise ValueError("必须提供 image_path 或 image 参数")

            logger.info("开始识别验证码...")

            # 预处理
            if preprocess:
                processed_img = self.preprocess_image(img)
            else:
                processed_img = img

            # 使用 Tesseract 识别
            # 尝试中英文识别
            config = r'--oem 3 --psm 7 -c tessedit_char_whitelist=0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'
            text = pytesseract.image_to_string(processed_img, lang='chi_sim+eng', config=config)

            # 清理结果
            result = text.strip().replace(' ', '').replace('\n', '')

            logger.info(f"验证码识别结果: {result}")
            return result

        except Exception as e:
            logger.error(f"验证码识别失败: {str(e)}")
            return None

    def recognize_with_fallback(self, image_path=None, image=None):
        """
        使用多种方法尝试识别验证码

        Args:
            image_path: 验证码图片路径
            image: PIL Image 对象或 numpy 数组（与image_path二选一）

        Returns:
            识别出的验证码文本，如果失败返回None
        """
        # 方法1: 直接识别
        result = self.recognize(image_path, image, preprocess=False)
        if result and len(result) >= 4:
            return result

        # 方法2: 预处理后识别
        result = self.recognize(image_path, image, preprocess=True)
        if result and len(result) >= 4:
            return result

        # 方法3: 增强对比度后识别
        if isinstance(image, Image.Image):
            enhancer = ImageEnhance.Contrast(image)
            enhanced = enhancer.enhance(2.0)
            result = self.recognize(image=enhanced, preprocess=True)
            if result and len(result) >= 4:
                return result

        logger.warning("所有验证码识别方法均失败")
        return None


if __name__ == "__main__":
    # 测试验证码识别
    import sys

    logging.basicConfig(level=logging.INFO)

    if len(sys.argv) > 1:
        recognizer = CaptchaRecognizer()
        result = recognizer.recognize(image_path=sys.argv[1])
        print(f"识别结果: {result}")
    else:
        print("用法: python captcha_recognizer.py <验证码图片路径>")
