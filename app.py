import subprocess
import os
import sys
from flask import Flask, send_file

app = Flask(__name__)

# 현재 파일(app.py)이 있는 폴더의 절대 경로를 구합니다.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

@app.route('/')
def index():
    return """
    <html>
        <head>
            <title>Test Automation Dashboard</title>
            <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
        </head>
        <body class="container mt-5">
            <h1>DemoBlaze Automation Suite</h1>
            <p>POM 구조로 작성된 테스트를 실행합니다.</p>
            <form action="/run_tests" method="post">
                <button type="submit" class="btn btn-primary btn-lg">Run All Tests</button>
            </form>
            <br>
            <a href="/report" target="_blank">View Last Report (새창)</a>
        </body>
    </html>
    """

@app.route('/run_tests', methods=['POST'])
def run_tests():
    # templates 폴더가 없으면 생성
    templates_dir = os.path.join(BASE_DIR, 'templates')
    if not os.path.exists(templates_dir):
        os.makedirs(templates_dir)
        
    try:
        # pytest 실행 (항상 프로젝트 폴더 기준)
        result = subprocess.run(
            [sys.executable, '-m', 'pytest'], 
            capture_output=True, 
            text=True,
            cwd=BASE_DIR
        )
        
        output_log = result.stdout
        if result.stderr:
            output_log += "\n=== 에러 로그 (STDERR) ===\n" + result.stderr
            
        return f"""
        <html>
            <body>
                <h2>Tests Execution Finished (Code: {result.returncode})</h2>
                <pre style="background: #f4f4f4; padding: 15px; border-radius: 5px;">{output_log}</pre>
                <div class="mt-3">
                    <a href="/report" target="_blank" class="btn btn-success">View HTML Report</a>
                    <a href="/" class="btn btn-secondary">Go Back</a>
                </div>
            </body>
        </html>
        """
    except Exception as e:
        return f"Error: {str(e)}"

@app.route('/report')
def show_report():
    # 1. 파일 경로를 절대 경로로 확실하게 생성
    report_path = os.path.join(BASE_DIR, 'templates', 'report.html')
    
    # 2. 파일 존재 여부 확인 및 디버깅 메시지 출력
    if not os.path.exists(report_path):
        return f"""
        <html>
            <body style="font-family: sans-serif; padding: 20px;">
                <h2 style="color: red;">리포트 파일을 찾을 수 없습니다!</h2>
                <p>서버가 찾으려고 시도한 경로는 다음과 같습니다:</p>
                <code style="background: #eee; padding: 5px;">{report_path}</code>
                <hr>
                <h4>해결 방법:</h4>
                <ol>
                    <li>테스트가 에러 없이 끝까지 완료되었는지 확인해주세요.</li>
                    <li>pytest-html이 설치되어 있는지 확인해주세요 (<code>pip install pytest-html</code>).</li>
                </ol>
                <a href="/">돌아가기</a>
            </body>
        </html>
        """
        
    try:
        # 3. 파일 전송
        return send_file(report_path)
    except Exception as e:
        return f"파일을 여는 중 에러 발생: {str(e)}"

if __name__ == '__main__':
    app.run(debug=True, port=5000)