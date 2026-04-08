# exporter.py
import csv
import json
import os
from datetime import datetime

class DataExporter:
    def __init__(self, directory="reports"):
        self.directory = directory
        # 自动创建报告目录
        if not os.path.exists(self.directory):
            os.makedirs(self.directory)

    def to_csv(self, target, results):
        """导出为 CSV 格式，方便 Excel 打开"""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"scan_report_{timestamp}.csv"
        filepath = os.path.join(self.directory, filename)
        
        try:
            with open(filepath, 'w', newline='', encoding='utf-8-sig') as f:
                writer = csv.writer(f)
                # 写入学术化的表头
                writer.writerow(['Target URL', 'Injection Payload', 'Response Delta (L)', 'Detection Status'])
                for res in results:
                    writer.writerow([target, res['payload'], res['diff'], res['status']])
            return filename
        except Exception as e:
            print(f"导出失败: {e}")
            return None

    def to_json(self, target, results):
        """导出为 JSON 格式，方便后续算法分析"""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"scan_data_{timestamp}.json"
        filepath = os.path.join(self.directory, filename)
        
        data = {
            "target": target,
            "scan_time": str(datetime.now()),
            "results": results
        }
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
        return filename