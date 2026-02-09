import platform
import socket
import requests
import uuid

def get_system_info():
    """Gathers basic reconnaissance info about the target."""
    info = {
        "os": platform.system(),
        "os_release": platform.release(),
        "os_version": platform.version(),
        "machine": platform.machine(),
        "hostname": socket.gethostname(),
        "ip_address": socket.gethostbyname(socket.gethostname()),
        "mac_address": ':'.join(['{:02x}'.format((uuid.getnode() >> ele) & 0xff) for ele in range(0,8*6,8)][::-1]),
        "processor": platform.processor()
    }
    
    # Try to get external IP (Simulated/Real)
    try:
        info["public_ip"] = requests.get("https://api.ipify.org", timeout=3).text
    except:
        info["public_ip"] = "Unknown"
        
    return info
