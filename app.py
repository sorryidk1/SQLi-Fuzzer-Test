from flask import Flask, render_template, request
from generator import PayloadGenerator
from engine import DetectionEngine
from analyzer import DecisionMaker
from exporter import DataExporter

app = Flask(__name__)

# 初始化三个模块
gen = PayloadGenerator()
eng = DetectionEngine()
dec = DecisionMaker()
exp = DataExporter()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/scan', methods=['POST'])
def scan():
    target = request.form.get('url')
    
    # --- 核心修正：先把基准数据拿到手，它是所有对比的前提 ---
    base_data = eng.get_resp_fingerprint(target + "1")
    
    # 简单的容错：如果连不上目标，直接返回错误
    if not base_data:
        return "目标 URL 无法访问，请检查靶场状态"

    # 步骤 1：探测阶段（确定闭合方式）
    probe_chars = ["'", '"', ")", "')"]
    found_hint = None
    for char in probe_chars:
        res = eng.get_resp_fingerprint(target + char)
        # 现在 base_data 已经定义好了，不会报错了
        if dec.analyze(base_data, res) != "🟢 安全": 
            found_hint = char  
            break

    # 步骤 2：智能生成阶段
    # 把抓到的 hint 传给生成器
    fuzz_list = gen.generate(20, target_hint=found_hint)
    
    results = []
    # 步骤 3：批量探测
    for p in fuzz_list:
        curr_data = eng.get_resp_fingerprint(target + p)
        # 步骤 4：调用分析模块下结论
        status = dec.analyze(base_data, curr_data)
        
        # 计算长度差值
        diff = 0
        if curr_data:
            diff = curr_data["length"] - base_data["length"]
            
        results.append({
            "payload": p,
            "diff": diff,
            "status": status
        })
        
    report_name = exp.to_csv(target, results)
    exp.to_json(target, results) # 顺便存个 JSON 备份
    
    return render_template('index.html', results=results, target=target, report_file=report_name)
    
    # 2. 调用引擎获取基准
    base_data = eng.get_resp_fingerprint(target + "1")
    
    results = []
    for p in fuzz_list:
        # 3. 调用引擎探测 Payload
        curr_data = eng.get_resp_fingerprint(target + p)
        # 4. 调用分析模块下结论
        status = dec.analyze(base_data, curr_data)
        
        results.append({
            "payload": p,
            "diff": curr_data["length"] - base_data["length"] if curr_data else 0,
            "status": status
        })
    return render_template('index.html', results=results, target=target)

if __name__ == '__main__':
    app.run(debug=True, port=5000)