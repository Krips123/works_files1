import psutil

def get_system_info():
    cpu = psutil.cpu_percent()
    ram = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent

    return f"CPU: {cpu}%\nRAM: {ram}%\nDisk: {disk}%"
