from flask import Flask, request, jsonify
from scanner import run_scanner

app = Flask(__name__)

@app.route('/api/scan-ports', methods=['POST'])
def scan_ports_endpoint():
    data = request.get_json()
    
    if not data or 'target' not in data:
        return jsonify({"error": "No target provided in payload"}), 400
        
    target = data['target']
    
    # Run the recon engine
    report = run_scanner(target)
    
    if "error" in report:
        return jsonify({"status": "failed", "error": report["error"]}), 400
        
    return jsonify({
        "status": "success",
        "recon_report": report
    }), 200

if __name__ == '__main__':
    print("🛰️ Sentinel Port Scanner API is live on port 5003...")
    # Using Port 5003 to keep it separated from your other microservices
    app.run(host='0.0.0.0', port=5003)