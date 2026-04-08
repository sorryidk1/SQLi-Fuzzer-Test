# analyzer.py

class DecisionMaker:
    def __init__(self):
        # 1. 报错指纹库 (Signature-based)
        self.error_signatures = [
            "sql syntax", "mysql_fetch", "native client", 
            "syntax error", "unclosed quotation mark",
            "mysql_num_rows", "warning: mysql"
        ]

    def analyze(self, base, current):
        """
        多维指纹判定算法
        :param base: 正常请求的响应数据 (基准)
        :param current: 带有 Payload 的响应数据
        """
        if not current or not base:
            return "❌ 连接异常"

        # 获取数据
        base_content = base['content'].lower()
        curr_content = current['content'].lower()
        base_len = base['length']
        curr_len = current['length']
        
        # --- 维度一：报错指纹检测 ---
        # 逻辑：只有当当前页面有报错，且基准页面没报错时，才判定为有效报错
        has_new_error = False
        for sig in self.error_signatures:
            if sig in curr_content and sig not in base_content:
                has_new_error = True
                break
        
        if has_new_error:
            return f"🔴 触发报错注入 (ΔL:{curr_len - base_len})"

        # --- 维度二：布尔逻辑/结构偏离检测 ---
        # 逻辑：计算长度偏离比例，排除掉时间戳等微小噪声（阈值设为 5%）
        diff = abs(curr_len - base_len)
        deviation_ratio = diff / base_len if base_len > 0 else 0
        
        if deviation_ratio > 0.05:
            # 如果长度变短，通常是 Logic False (1=2) 导致内容消失
            # 如果长度变长，可能是 Logic True (1=1) 导致数据堆叠
            direction = "增加" if curr_len > base_len else "减小"
            return f"🟠 结构异常 (长度{direction} {deviation_ratio:.1%})"

        # --- 维度三：时间延迟检测 (盲注必备) ---
        # 逻辑：对比响应耗时
        time_diff = current['time'] - base['time']
        if time_diff > 3.0: # 延迟超过 3 秒判定为盲注
            return f"⏳ 疑似时间盲注 (延迟:{time_diff:.1f}s)"

        return "🟢 安全"

    def judge_sensitivity(self, response, base):
        """
        侦察函数：判定目标对哪个闭合符敏感
        用于给 app.py 提供 'target_hint'
        """
        if not response or not base: return False
        
        diff_ratio = abs(response['length'] - base['length']) / base['length']
        # 只要有报错或长度偏离超过 2%，就认为这个符号是“有效钥匙”
        return diff_ratio > 0.02 or any(sig in response['content'].lower() for sig in self.error_signatures)