# engine.py
import requests
import time

class DetectionEngine:
    def __init__(self):
        self.proxies = {"http": None, "https": None}
        self.timeout = 10
        # 在dvwa中需要验证登录 
        self.headers = {
            "Cookie": "PHPSESSID=teb65u40afn4qe7l1taqilaag7; security=high",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Referer": "http://127.0.0.1/DVWA/vulnerabilities/sqli/"
        }
        

    def get_resp_fingerprint(self, target_url):
        """获取目标 URL 的响应指纹（长度、时间、内容）"""
        try:
        #  print(f"[*] Sending Payload: {target_url}")

            start = time.time()
            res = requests.get(target_url, headers=self.headers, proxies=self.proxies, timeout=self.timeout)

            # 如果返回了登录页的内容，说明 Cookie 失效了
            if "login.php" in res.url:
                print("⚠️ 警告：Cookie 已过期，请重新获取 PHPSESSID！")
                return None

            return {
                "length": len(res.text),
                "content": res.text,
                "time": time.time() - start
            }
        except Exception as e:
            print(f"❌ 请求出错: {e}")
            return None