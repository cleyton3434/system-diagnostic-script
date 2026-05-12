import platform
import socket
import psutil
from datetime import datetime

def print_header(title):
    print("\n" + "="*50)
    print(f"  {title}")
    print("="*50)

def get_system_info():
    print_header("SYSTEM DIAGNOSTIC REPORT")
    print(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    
    print_header("Operating System")
    print(f"OS: {platform.system()}")
    print(f"Version: {platform.release()}")
    print(f"Architecture: {platform.machine()}")
    
    print_header("Network Information")
    print(f"Hostname: {socket.gethostname()}")
    try:
        print(f"IP Address: {socket.gethostbyname(socket.gethostname())}")
    except:
        print("IP Address: Unable to retrieve")
    
    print_header("CPU Information")
    print(f"Physical cores: {psutil.cpu_count(logical=False)}")
    print(f"Total cores: {psutil.cpu_count(logical=True)}")
    print(f"CPU Usage: {psutil.cpu_percent(interval=1)}%")
    
    print_header("Memory Information")
    memory = psutil.virtual_memory()
    print(f"Total: {memory.total / (1024**3):.2f} GB")
    print(f"Available: {memory.available / (1024**3):.2f} GB")
    print(f"Used: {memory.used / (1024**3):.2f} GB ({memory.percent}%)")
    
    print_header("Disk Information")
    disk = psutil.disk_usage('/')
    print(f"Total: {disk.total / (1024**3):.2f} GB")
    print(f"Used: {disk.used / (1024**3):.2f} GB ({disk.percent}%)")
    print(f"Free: {disk.free / (1024**3):.2f} GB")
    
    print("\n" + "="*50)
    print("  End of Report")
    print("="*50 + "\n")

if __name__ == "__main__":
    get_system_info()
