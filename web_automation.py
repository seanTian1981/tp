import time
import logging
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.common.exceptions import TimeoutException, NoSuchElementException

logger = logging.getLogger(__name__)


class WebAutomation:
    """网页自动化操作类"""

    def __init__(self, headless=False, chrome_driver_path=None):
        """
        初始化浏览器驱动

        Args:
            headless: 是否使用无头模式
            chrome_driver_path: ChromeDriver 路径，如果为None则自动下载
        """
        chrome_options = Options()

        if headless:
            chrome_options.add_argument('--headless')

        # 常用Chrome选项
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--disable-blink-features=AutomationControlled')
        chrome_options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')

        # 初始化驱动
        if chrome_driver_path:
            service = Service(chrome_driver_path)
            self.driver = webdriver.Chrome(service=service, options=chrome_options)
        else:
            self.driver = webdriver.Chrome(
                service=Service(ChromeDriverManager().install()),
                options=chrome_options
            )

        self.wait = WebDriverWait(self.driver, 10)
        logger.info("浏览器驱动初始化成功")

    def navigate_to_url(self, url):
        """
        导航到指定URL

        Args:
            url: 目标网址
        """
        try:
            logger.info(f"正在访问: {url}")
            self.driver.get(url)
            time.sleep(2)  # 等待页面初步加载
            return True
        except Exception as e:
            logger.error(f"访问URL失败: {str(e)}")
            return False

    def find_element_by_text(self, text, tag=None, timeout=10):
        """
        根据文本内容查找元素

        Args:
            text: 要查找的文本
            tag: 元素标签名（如 'span', 'div' 等），None表示任意标签
            timeout: 超时时间（秒）

        Returns:
            找到的WebElement，未找到返回None
        """
        try:
            if tag:
                xpath = f"//{tag}[contains(text(), '{text}')]"
            else:
                xpath = f"//*[contains(text(), '{text}')]"

            element = WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located((By.XPATH, xpath))
            )
            logger.info(f"找到包含文本 '{text}' 的元素")
            return element
        except TimeoutException:
            logger.warning(f"未找到包含文本 '{text}' 的元素")
            return None

    def find_like_button(self, target_name, timeout=10):
        """
        查找目标用户旁边的点赞按钮

        Args:
            target_name: 目标用户姓名
            timeout: 超时时间（秒）

        Returns:
            点赞按钮元素，未找到返回None
        """
        try:
            # 策略1: 查找包含目标姓名的元素，然后在其附近找点赞按钮
            target_element = self.find_element_by_text(target_name, timeout=timeout)

            if target_element:
                # 尝试多种查找策略
                selectors = [
                    f".//ancestor::*[contains(@class, 'item') or contains(@class, 'row') or contains(@class, 'card')]//button",
                    f".//ancestor::*[contains(@class, 'item') or contains(@class, 'row') or contains(@class, 'card')]//a[@class='like']",
                    f".//ancestor::*[contains(@class, 'item') or contains(@class, 'row') or contains(@class, 'card')]//i[contains(@class, 'heart')]",
                    f".//ancestor::*[contains(@class, 'item') or contains(@class, 'row') or contains(@class, 'card')]//span[contains(text(), '赞')]/parent::*",
                    f".//following::button[1]",
                    f".//following::a[contains(@class, 'like')][1]",
                ]

                for selector in selectors:
                    try:
                        like_button = target_element.find_element(By.XPATH, selector)
                        # 确保元素可见且可点击
                        if like_button.is_displayed() and like_button.is_enabled():
                            logger.info(f"找到点赞按钮（策略: {selector}）")
                            return like_button
                    except NoSuchElementException:
                        continue

            # 策略2: 直接搜索可能包含点赞按钮的常见元素
            possible_selectors = [
                f"//*[contains(text(), '{target_name}')]//following::button",
                f"//*[contains(text(), '{target_name}')]//following::a[contains(@href, 'like')]",
                f"//*[contains(text(), '{target_name}')]/following-sibling::*//button",
            ]

            for selector in possible_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for elem in elements:
                        if elem.is_displayed() and elem.is_enabled():
                            logger.info(f"找到可能的点赞按钮（策略: {selector}）")
                            return elem
                except Exception:
                    continue

            logger.warning(f"未找到 '{target_name}' 的点赞按钮")
            return None

        except Exception as e:
            logger.error(f"查找点赞按钮时出错: {str(e)}")
            return None

    def click_element(self, element, scroll_into_view=True):
        """
        点击元素

        Args:
            element: 要点击的WebElement
            scroll_into_view: 是否滚动到元素可见

        Returns:
            是否点击成功
        """
        try:
            if scroll_into_view:
                self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
                time.sleep(0.5)

            # 使用JavaScript点击（更可靠）
            self.driver.execute_script("arguments[0].click();", element)
            logger.info("元素点击成功")
            time.sleep(1)  # 等待响应
            return True

        except Exception as e:
            logger.error(f"点击元素失败: {str(e)}")
            return False

    def is_captcha_present(self):
        """
        检测是否出现验证码

        Returns:
            如果有验证码返回True，否则返回False
        """
        try:
            # 常见的验证码元素选择器
            captcha_selectors = [
                "//img[contains(@src, 'captcha')]",
                "//img[contains(@alt, '验证码')]",
                "//img[contains(@class, 'captcha')]",
                "//canvas[contains(@class, 'captcha')]",
                "//input[contains(@placeholder, '验证码')]",
            ]

            for selector in captcha_selectors:
                elements = self.driver.find_elements(By.XPATH, selector)
                if elements and elements[0].is_displayed():
                    logger.info("检测到验证码")
                    return True

            return False
        except Exception as e:
            logger.warning(f"检测验证码时出错: {str(e)}")
            return False

    def get_captcha_image(self):
        """
        获取验证码图片

        Returns:
            PIL Image 对象，如果获取失败返回None
        """
        try:
            from PIL import Image
            import io

            # 查找验证码图片元素
            captcha_selectors = [
                "//img[contains(@src, 'captcha')]",
                "//img[contains(@alt, '验证码')]",
                "//img[contains(@class, 'captcha')]",
            ]

            for selector in captcha_selectors:
                elements = self.driver.find_elements(By.XPATH, selector)
                if elements:
                    img_element = elements[0]
                    # 获取图片URL
                    img_url = img_element.get_attribute('src')
                    logger.info(f"验证码图片URL: {img_url}")

                    if img_url.startswith('data:'):
                        # Base64 编码的图片
                        import base64
                        header, data = img_url.split(',', 1)
                        image_data = base64.b64decode(data)
                        return Image.open(io.BytesIO(image_data))
                    else:
                        # 从URL下载图片
                        response = self.driver.execute_script("""
                            var xhr = new XMLHttpRequest();
                            xhr.open('GET', arguments[0], true);
                            xhr.responseType = 'blob';
                            xhr.onload = function() {
                                var reader = new FileReader();
                                reader.onload = function() {
                                    window.result = reader.result;
                                };
                                reader.readAsDataURL(xhr.response);
                            };
                            xhr.send();
                        """, img_url)
                        time.sleep(1)

                        base64_data = self.driver.execute_script("return window.result;")
                        if base64_data:
                            header, data = base64_data.split(',', 1)
                            import base64
                            image_data = base64.b64decode(data)
                            return Image.open(io.BytesIO(image_data))

            return None

        except Exception as e:
            logger.error(f"获取验证码图片失败: {str(e)}")
            return None

    def input_captcha(self, captcha_text):
        """
        输入验证码

        Args:
            captcha_text: 验证码文本

        Returns:
            是否输入成功
        """
        try:
            # 查找验证码输入框
            input_selectors = [
                "//input[contains(@placeholder, '验证码')]",
                "//input[contains(@name, 'captcha')]",
                "//input[contains(@id, 'captcha')]",
            ]

            for selector in input_selectors:
                elements = self.driver.find_elements(By.XPATH, selector)
                if elements:
                    input_element = elements[0]
                    input_element.clear()
                    input_element.send_keys(captcha_text)
                    logger.info(f"验证码已输入: {captcha_text}")
                    return True

            logger.warning("未找到验证码输入框")
            return False

        except Exception as e:
            logger.error(f"输入验证码失败: {str(e)}")
            return False

    def submit_captcha(self):
        """
        提交验证码

        Returns:
            是否提交成功
        """
        try:
            # 查找提交按钮
            submit_selectors = [
                "//button[contains(text(), '确定')]",
                "//button[contains(text(), '提交')]",
                "//button[@type='submit']",
                "//input[@type='submit']",
            ]

            for selector in submit_selectors:
                elements = self.driver.find_elements(By.XPATH, selector)
                if elements:
                    submit_button = elements[0]
                    if submit_button.is_displayed() and submit_button.is_enabled():
                        self.click_element(submit_button)
                        logger.info("验证码已提交")
                        return True

            # 尝试按回车键
            from selenium.webdriver.common.keys import Keys
            self.driver.find_element(By.TAG_NAME, 'body').send_keys(Keys.ENTER)
            logger.info("已按回车键提交验证码")
            return True

        except Exception as e:
            logger.error(f"提交验证码失败: {str(e)}")
            return False

    def scroll_page(self, distance=500):
        """
        滚动页面

        Args:
            distance: 滚动距离（像素）
        """
        try:
            self.driver.execute_script(f"window.scrollBy(0, {distance});")
            time.sleep(0.5)
        except Exception as e:
            logger.error(f"滚动页面失败: {str(e)}")

    def wait_for_page_load(self, timeout=30):
        """
        等待页面加载完成

        Args:
            timeout: 超时时间（秒）
        """
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda driver: driver.execute_script("return document.readyState") == "complete"
            )
            logger.info("页面加载完成")
            return True
        except TimeoutException:
            logger.warning("页面加载超时")
            return False

    def get_screenshot(self, filename=None):
        """
        获取屏幕截图

        Args:
            filename: 保存路径，如果为None则返回PIL Image对象

        Returns:
            如果filename为None返回PIL Image对象，否则保存到文件并返回True
        """
        try:
            from PIL import Image
            import io

            screenshot = self.driver.get_screenshot_as_png()

            if filename:
                with open(filename, 'wb') as f:
                    f.write(screenshot)
                logger.info(f"截图已保存: {filename}")
                return True
            else:
                return Image.open(io.BytesIO(screenshot))

        except Exception as e:
            logger.error(f"获取截图失败: {str(e)}")
            return None

    def quit(self):
        """关闭浏览器"""
        try:
            self.driver.quit()
            logger.info("浏览器已关闭")
        except Exception as e:
            logger.error(f"关闭浏览器失败: {str(e)}")


if __name__ == "__main__":
    # 测试代码
    import sys

    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )

    if len(sys.argv) > 1:
        url = sys.argv[1]
        automation = WebAutomation()
        automation.navigate_to_url(url)
        time.sleep(5)
        automation.quit()
    else:
        print("用法: python web_automation.py <目标URL>")
