import socket
from concurrent.futures import ThreadPoolExecutor

print("📡 Booting up Sentinel Phase 5: Active Network Reconnaissance...")

# A dictionary of the most critical ports to check
COMMON_PORTS = {
    21: "FTP (File Transfer)",
    22: "SSH (Secure Shell)",
    23: "Telnet (Unencrypted Admin)",
    25: "SMTP (Email)",
    53: "DNS (Domain Name System)",
    80: "HTTP (Web Traffic)",
    110: "POP3 (Email)",
    143: "IMAP (Email)",
    443: "HTTPS (Secure Web)",
    3306: "MySQL (Database)",
    3389: "RDP (Remote Desktop)",
    5003: "Sentinel Phase 5 API",
    8080: "HTTP Alternate"
    
}

def scan_port(target_ip, port):
    """Attempts to connect to a single port."""
    try:
        # Create a raw network socket (IPv4, TCP)
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        # 1-second timeout so it doesn't hang forever on closed ports
        sock.settimeout(1.0) 
        
        # connect_ex returns 0 if the connection was successful (port is open)
        result = sock.connect_ex((target_ip, port))
        sock.close()
        
        if result == 0:
            return port, True
        return port, False
    except Exception:
        return port, False

def run_scanner(target):
    open_ports = []
    
    try:
        # Resolve the domain name (like scanme.nmap.org) into a raw IP
        target_ip = socket.gethostbyname(target)
    except socket.gaierror:
        return {"error": f"Hostname '{target}' could not be resolved."}

    print(f"\n🔍 Commencing scan on {target} ({target_ip})...")
    
    # Use 10 "workers" to scan multiple ports simultaneously
    with ThreadPoolExecutor(max_workers=10) as executor:
        # Launch a scan for every port in our dictionary
        futures = [executor.submit(scan_port, target_ip, port) for port in COMMON_PORTS.keys()]
        
        for future in futures:
            port, is_open = future.result()
            if is_open:
                open_ports.append({"port": port, "service": COMMON_PORTS[port]})
                print(f"  [+] Port {port} is OPEN ({COMMON_PORTS[port]})")

    # Calculate basic vulnerability risk
    risk_level = "LOW"
    critical_ports = [21, 23, 3389] # FTP, Telnet, RDP are high risk if exposed
    
    for p in open_ports:
        if p['port'] in critical_ports:
            risk_level = "HIGH (Critical Management Ports Exposed)"
            break

    return {
        "target": target,
        "resolved_ip": target_ip,
        "total_open": len(open_ports),
        "open_ports": open_ports,
        "risk_assessment": risk_level
    }