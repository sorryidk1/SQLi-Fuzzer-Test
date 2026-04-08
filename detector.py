# detector.py
import requests

class SQLiScanner:
    def __init__(self):
        # 强制不走代理，解决本地 127.0.0.1 访问问题
        self.proxies = {"http": None, "https": None}
        self.payloads = ["1", "1'", "1' --+", "1\")", "1') --+"]

    def get_payloads(self):
        return self.payloads

    def check_url(self, target_url):
        """发送请求并返回页面长度和内容"""
        try:
            response = requests.get(target_url, proxies=self.proxies, timeout=5)
            return len(response.text), response.text
        except Exception as e:
            return 0, str(e)

    def analyze_diff(self, base_len, current_len):
        """计算长度差异"""
        return current_len - base_len