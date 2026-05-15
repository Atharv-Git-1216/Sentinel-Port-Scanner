from flask import Flask, request, jsonify
from scanner import run_scanner

app = Flask(__name__)

@app.route('/api/scan-ports', methods=['POST'])
def scan_ports_endpoint():
    data = request.get_json()
    
    if not data or 'target' not in data:
        return jsonify({"error": "No target provided in payload"}), 400
        
    target = data['target']
    
    # Allow the user to specify a range, or default to 1-1024
    start_port = data.get('start_port', 1)
    end_port = data.get('end_port', 1024)
    
    # Run the deep recon engine
    report = run_scanner(target, start_port, end_port)
    
    if "error" in report:
        return jsonify({"status": "failed", "error": report["error"]}), 400
        
    return jsonify({
        "status": "success",
        "recon_report": report
    }), 200

if __name__ == '__main__':
    print("🛰️ Sentinel Deep Port Scanner API is live on port 5003...")
    app.run(host='0.0.0.0', port=5003)