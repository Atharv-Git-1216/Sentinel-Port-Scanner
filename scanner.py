import socket
from concurrent.futures import ThreadPoolExecutor

print("📡 Booting up Sentinel Phase 5: Deep Network Reconnaissance...")

def get_service_name(port):
    """Dynamically asks the OS for the official service name of a port."""
    try:
        return socket.getservbyport(port)
    except OSError:
        return "Unknown Service"

def scan_port(target_ip, port):
    """Attempts to connect to a single port."""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        # Reduced timeout to 0.5s. When scanning 1000s of ports, 1s is too slow!
        sock.settimeout(0.5) 
        
        result = sock.connect_ex((target_ip, port))
        sock.close()
        
        if result == 0:
            service_name = get_service_name(port)
            return port, True, service_name
        return port, False, None
    except Exception:
        return port, False, None

def run_scanner(target, start_port=1, end_port=1024):
    """
    Scans a range of ports. Defaults to 1-1024 (Well-Known Ports) 
    if the user doesn't specify.
    """
    open_ports = []
    
    try:
        target_ip = socket.gethostbyname(target)
    except socket.gaierror:
        return {"error": f"Hostname '{target}' could not be resolved."}

    print(f"\n🔍 Commencing Deep Scan on {target} ({target_ip})...")
    print(f"🎯 Target Range: Ports {start_port} to {end_port}")
    
    # Increased workers to 50 for much faster mass-scanning
    with ThreadPoolExecutor(max_workers=50) as executor:
        # Create a list of futures for the custom range
        futures = [executor.submit(scan_port, target_ip, port) for port in range(start_port, end_port + 1)]
        
        for future in futures:
            port, is_open, service = future.result()
            if is_open:
                # Format the service name nicely
                service_display = service.upper() if service else "UNKNOWN"
                open_ports.append({"port": port, "service": service_display})
                print(f"  [+] Port {port} is OPEN ({service_display})")

    # Risk Assessment Logic
    risk_level = "LOW"
    critical_ports = [21, 23, 3389, 445, 139] # Added SMB ports (445, 139) used in ransomware attacks
    
    for p in open_ports:
        if p['port'] in critical_ports:
            risk_level = "HIGH (Critical Management or File Sharing Ports Exposed)"
            break

    return {
        "target": target,
        "resolved_ip": target_ip,
        "ports_scanned": f"{start_port}-{end_port}",
        "total_open": len(open_ports),
        "open_ports": open_ports,
        "risk_assessment": risk_level
    }