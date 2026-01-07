import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import threading
import logging
import os
from datetime import datetime

from web_automation import WebAutomation
from captcha_recognizer import CaptchaRecognizer

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)


class AutoLikeApp:
    """尚鹤翔自动点赞工具 - GUI主程序"""

    def __init__(self, root):
        self.root = root
        self.root.title("尚鹤翔自动点赞工具")
        self.root.geometry("800x700")

        # 初始化变量
        self.target_name = tk.StringVar(value="尚鹤翔")
        self.url = tk.StringVar(value="https://program.hljtv.com/my/gdljtp")
        self.max_retries = tk.IntVar(value=3)
        self.wait_time = tk.DoubleVar(value=2.0)
        self.tesseract_path = tk.StringVar()
        self.headless = tk.BooleanVar(value=False)

        # 自动化对象
        self.automation = None
        self.captcha_recognizer = None

        # 工作线程
        self.working_thread = None
        self.is_running = False

        # 创建界面
        self.create_widgets()

    def create_widgets(self):
        """创建GUI组件"""
        # 主框架
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # 配置行列权重
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(6, weight=1)

        # 标题
        title_label = ttk.Label(
            main_frame,
            text="尚鹤翔自动点赞工具",
            font=('Arial', 16, 'bold')
        )
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))

        # 配置区域
        config_frame = ttk.LabelFrame(main_frame, text="配置选项", padding="10")
        config_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        config_frame.columnconfigure(1, weight=1)

        # 目标URL
        ttk.Label(config_frame, text="目标网址:").grid(row=0, column=0, sticky=tk.W, pady=5)
        url_entry = ttk.Entry(config_frame, textvariable=self.url, width=60)
        url_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), pady=5)

        # 目标姓名
        ttk.Label(config_frame, text="目标姓名:").grid(row=1, column=0, sticky=tk.W, pady=5)
        name_entry = ttk.Entry(config_frame, textvariable=self.target_name, width=30)
        name_entry.grid(row=1, column=1, sticky=tk.W, pady=5)

        # 最大重试次数
        ttk.Label(config_frame, text="最大重试次数:").grid(row=2, column=0, sticky=tk.W, pady=5)
        retry_spinbox = ttk.Spinbox(config_frame, from_=1, to=10, textvariable=self.max_retries, width=10)
        retry_spinbox.grid(row=2, column=1, sticky=tk.W, pady=5)

        # 等待时间
        ttk.Label(config_frame, text="等待时间(秒):").grid(row=3, column=0, sticky=tk.W, pady=5)
        wait_spinbox = ttk.Spinbox(config_frame, from_=0.5, to=10.0, increment=0.5, textvariable=self.wait_time, width=10)
        wait_spinbox.grid(row=3, column=1, sticky=tk.W, pady=5)

        # Tesseract路径
        ttk.Label(config_frame, text="Tesseract路径:").grid(row=4, column=0, sticky=tk.W, pady=5)
        tesseract_entry = ttk.Entry(config_frame, textvariable=self.tesseract_path, width=50)
        tesseract_entry.grid(row=4, column=1, sticky=(tk.W, tk.E), pady=5)
        ttk.Button(config_frame, text="浏览", command=self.browse_tesseract).grid(row=4, column=2, padx=5)

        # 无头模式
        headless_check = ttk.Checkbutton(config_frame, text="无头模式（后台运行）", variable=self.headless)
        headless_check.grid(row=5, column=0, columnspan=2, sticky=tk.W, pady=5)

        # 操作按钮区域
        button_frame = ttk.LabelFrame(main_frame, text="操作", padding="10")
        button_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)

        # 启动浏览器按钮
        start_browser_btn = ttk.Button(
            button_frame,
            text="启动浏览器",
            command=self.start_browser
        )
        start_browser_btn.grid(row=0, column=0, padx=5, pady=5)

        # 执行点赞按钮
        auto_like_btn = ttk.Button(
            button_frame,
            text="执行点赞",
            command=self.auto_like
        )
        auto_like_btn.grid(row=0, column=1, padx=5, pady=5)

        # 停止按钮
        stop_btn = ttk.Button(
            button_frame,
            text="停止",
            command=self.stop_operation,
            state=tk.DISABLED
        )
        stop_btn.grid(row=0, column=2, padx=5, pady=5)
        self.stop_btn = stop_btn

        # 关闭浏览器按钮
        close_browser_btn = ttk.Button(
            button_frame,
            text="关闭浏览器",
            command=self.close_browser
        )
        close_browser_btn.grid(row=0, column=3, padx=5, pady=5)

        # 日志区域
        log_frame = ttk.LabelFrame(main_frame, text="操作日志", padding="10")
        log_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        log_frame.columnconfigure(0, weight=1)
        log_frame.rowconfigure(0, weight=1)

        # 日志文本框
        self.log_text = scrolledtext.ScrolledText(log_frame, height=20, state=tk.DISABLED)
        self.log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # 清空日志按钮
        clear_log_btn = ttk.Button(log_frame, text="清空日志", command=self.clear_log)
        clear_log_btn.grid(row=1, column=0, pady=5)

        # 状态栏
        self.status_var = tk.StringVar(value="就绪")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W)
        status_bar.grid(row=7, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 0))

    def log_message(self, message):
        """添加日志消息"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}] {message}\n"

        self.log_text.config(state=tk.NORMAL)
        self.log_text.insert(tk.END, log_entry)
        self.log_text.see(tk.END)
        self.log_text.config(state=tk.DISABLED)

        logger.info(message)

    def clear_log(self):
        """清空日志"""
        self.log_text.config(state=tk.NORMAL)
        self.log_text.delete(1.0, tk.END)
        self.log_text.config(state=tk.DISABLED)

    def browse_tesseract(self):
        """浏览Tesseract路径"""
        filename = filedialog.askopenfilename(
            title="选择Tesseract可执行文件",
            filetypes=[("可执行文件", "*.exe"), ("所有文件", "*.*")]
        )
        if filename:
            self.tesseract_path.set(filename)

    def start_browser(self):
        """启动浏览器"""
        if self.automation is not None:
            messagebox.showwarning("警告", "浏览器已经启动！")
            return

        try:
            self.log_message("正在启动浏览器...")
            self.status_var.set("正在启动浏览器...")

            self.automation = WebAutomation(
                headless=self.headless.get(),
                chrome_driver_path=None
            )

            # 初始化验证码识别器
            self.captcha_recognizer = CaptchaRecognizer(
                tesseract_path=self.tesseract_path.get() or None
            )

            # 导航到目标URL
            if self.automation.navigate_to_url(self.url.get()):
                self.log_message(f"成功访问: {self.url.get()}")
                self.status_var.set("浏览器已启动")
            else:
                self.log_message("访问URL失败")
                self.status_var.set("访问失败")

        except Exception as e:
            self.log_message(f"启动浏览器失败: {str(e)}")
            self.status_var.set("启动失败")
            messagebox.showerror("错误", f"启动浏览器失败: {str(e)}")

    def close_browser(self):
        """关闭浏览器"""
        if self.automation is None:
            return

        try:
            self.automation.quit()
            self.automation = None
            self.captcha_recognizer = None
            self.log_message("浏览器已关闭")
            self.status_var.set("就绪")
        except Exception as e:
            self.log_message(f"关闭浏览器失败: {str(e)}")

    def stop_operation(self):
        """停止操作"""
        self.is_running = False
        self.log_message("正在停止操作...")
        self.stop_btn.config(state=tk.DISABLED)
        self.status_var.set("正在停止...")

    def auto_like(self):
        """执行自动点赞"""
        if self.automation is None:
            messagebox.showwarning("警告", "请先启动浏览器！")
            return

        if self.is_running:
            messagebox.showwarning("警告", "操作正在进行中！")
            return

        # 在新线程中执行
        self.working_thread = threading.Thread(target=self._auto_like_thread, daemon=True)
        self.working_thread.start()

    def _auto_like_thread(self):
        """自动点赞线程"""
        self.is_running = True
        self.stop_btn.config(state=tk.NORMAL)
        self.status_var.set("正在执行点赞...")

        try:
            target_name = self.target_name.get()
            max_retries = self.max_retries.get()
            wait_time = self.wait_time.get()

            self.log_message(f"开始为 '{target_name}' 点赞")

            for attempt in range(1, max_retries + 1):
                if not self.is_running:
                    self.log_message("操作已停止")
                    break

                self.log_message(f"尝试第 {attempt} 次...")

                # 检查是否有验证码
                if self.automation.is_captcha_present():
                    self.log_message("检测到验证码，正在识别...")

                    # 获取验证码图片
                    captcha_img = self.automation.get_captcha_image()
                    if captcha_img:
                        # 识别验证码
                        captcha_text = self.captcha_recognizer.recognize_with_fallback(image=captcha_img)

                        if captcha_text:
                            self.log_message(f"验证码识别结果: {captcha_text}")

                            # 输入验证码
                            if self.automation.input_captcha(captcha_text):
                                # 提交验证码
                                self.automation.submit_captcha()
                                import time
                                time.sleep(2)
                            else:
                                self.log_message("输入验证码失败")
                        else:
                            self.log_message("验证码识别失败，请手动输入")
                            # 可以在这里添加手动输入验证码的UI
                            messagebox.showinfo("提示", "验证码识别失败，请在浏览器中手动输入验证码后点击确定")
                    else:
                        self.log_message("获取验证码图片失败")

                # 查找点赞按钮
                like_button = self.automation.find_like_button(target_name, timeout=5)

                if like_button:
                    # 点击点赞
                    if self.automation.click_element(like_button):
                        self.log_message(f"成功为 '{target_name}' 点赞！")
                        self.status_var.set("点赞成功")
                        messagebox.showinfo("成功", f"成功为 '{target_name}' 点赞！")
                        break
                    else:
                        self.log_message("点击点赞按钮失败")
                else:
                    self.log_message(f"未找到 '{target_name}' 的点赞按钮")

                # 滚动页面尝试寻找
                if attempt < max_retries:
                    self.log_message("滚动页面继续查找...")
                    self.automation.scroll_page(500)
                    import time
                    time.sleep(wait_time)

            else:
                self.log_message(f"达到最大重试次数 ({max_retries})，操作失败")
                self.status_var.set("操作失败")
                messagebox.showwarning("失败", "未找到目标或点击失败，请检查日志")

        except Exception as e:
            self.log_message(f"执行点赞时出错: {str(e)}")
            self.status_var.set("操作出错")
            messagebox.showerror("错误", f"执行点赞时出错: {str(e)}")

        finally:
            self.is_running = False
            self.stop_btn.config(state=tk.DISABLED)

    def on_closing(self):
        """窗口关闭事件"""
        if self.is_running:
            if not messagebox.askyesno("确认", "操作正在进行中，确定要退出吗？"):
                return
            self.stop_operation()

        self.close_browser()
        self.root.destroy()


def main():
    """主函数"""
    root = tk.Tk()
    app = AutoLikeApp(root)

    # 设置窗口关闭事件
    root.protocol("WM_DELETE_WINDOW", app.on_closing)

    # 启动应用
    root.mainloop()


if __name__ == "__main__":
    main()
