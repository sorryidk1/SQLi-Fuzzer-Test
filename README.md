SQLi-Fuzzer-Test 
🚀基于变异语法与多维特征感知的自动化 SQL 注入探测系统本项目是一个用于 Web 安全审计的自动化工具，专注于 SQL 注入漏洞的深度探测。系统通过启发式变异算法生成 Payload，并利用响应长度差分与报错指纹双重逻辑进行精确判定。

🌟 核心特性语法树变异引擎 (generator.py): 突破传统静态字典限制，支持基于产生式规则的闭合算子、逻辑种子及混淆因子的动态组合。
多维探测算法 (analyzer.py & engine.py):显式注入: 实时匹配数据库内核报错指纹。
布尔盲注: 基于响应长度偏差 ($\Delta L$) 的双重差分判定，有效过滤动态背景噪声。
时间盲注: 利用侧信道时间感知机制（Timeout 异常捕获）。
可视化控制台 (app.py): 基于 Flask 框架实现的交互式 Web 界面，支持探测任务的实时监控。
自动化审计报表 (exporter.py): 支持扫描结果自动持久化为 CSV/JSON 格式，便于实验数据回溯。

🛠️ 技术栈后端核心: 
Python 3.8+Web 
框架: Flask
网络通信: Requests
靶场环境: SQLi-Labs, DVWA

🚀 快速开始
1. 环境安装
   Bash
   git clone https://github.com/sorryidk1/SQLi-Fuzzer-Test.git
   cd SQLi-Fuzzer-Test
   pip install -r requirements.txt # 或者手动安装 pip install flask requests
2. 启动系统
   Bash
   python app.py
3. 访问控制台打开浏览器访问：http://127.0.0.1:5000，在界面中输入目标 URL 即可启动自动化探测任务。
