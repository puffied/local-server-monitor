from flask import Flask, jsonify, render_template
import psutil
import platform
import time

app = Flask(__name__)

# bytes into gb
def bytes_to_gb(bytes_value):
    return round(bytes_value / (1024 ** 3), 2)

def get_distro_name():
    if hasattr(platform, "freedesktop_os_release"):
        try:
            return platform.freedesktop_os_release().get("PRETTY_NAME", platform.system())
        except OSError:
            pass
    return platform.system()
         
OS_COLORS: dict[str, str] = {
    # Enterprise and Common Linux Server
    "debian": "#d70a53",
    "ubuntu": "#e95420",
    "red hat enterprise linux": "#ee0000",
    "rhel": "#ee0000",
    "rocky linux": "#10b981",
    "alma linux": "#0f4266",
    "almalinux": "#0f4266",
    "centos stream": "#932279",
    "suse linux enterprise": "#73ba25",
    "opensuse": "#73ba25",
    "fedora": "#51a2da",
    # Homelab, Lightweight and Rolling Linux
    "arch linux": "#1793d1",
    "void": "#478061",
    "void linux": "#478061",
    "alpine linux": "#0d597f",
    "gentoo": "#54487a",
    "nixos": "#5277c3",
    "proxmox ve": "#e57000",
    "truenas scale": "#0095d5",
    "unraid": "#f15a24",
    "raspberry pi os": "#c51a4a",
    # BSD and Storage OS
    "freebsd": "#ab2b28",
    "openbsd": "#f2ca30",
    "netbsd": "#ff6600",
    "dragonflybsd": "#8c2d19",
    "truenas core": "#0095d5",
    "pfsense": "#212121",
    "opnsense": "#d94f2b",
    # Network and Appliance OS
    "cisco ios": "#049fd9",
    "cisco ios xe": "#049fd9",
    "cisco ios xr": "#00bce7",
    "cisco nx-os": "#1ba0d7",
    "junos": "#84b135",
    "routeros": "#2f353d",
}

DEFAULT_OS_COLOR = "#f9fafb"


def get_os_color(os_name: str):
    return OS_COLORS.get(os_name.strip().lower(), DEFAULT_OS_COLOR)
    



@app.route("/")
def home():
    distro = get_distro_name()
    os_color = get_os_color(distro)
    return render_template("index.html", distro=distro, os_color=os_color)

@app.route("/stats")
def get_stats():
    # cpu utilisation (interval 1sec for exact data)
    cpu_percent = psutil.cpu_percent(interval=1)
    cpu_cores = psutil.cpu_count(logical=True)
    
    # ram
    ram = psutil.virtual_memory()
    ram_total = bytes_to_gb(ram.total)
    ram_used = bytes_to_gb(ram.used)
    ram_percent = ram.percent
    
    # root disk
    disk = psutil.disk_usage('/')
    disk_total = bytes_to_gb(disk.total)
    disk_used = bytes_to_gb(disk.used)
    disk_percent = disk.percent
    
    # system infos
    os_info = f"{platform.system()} {platform.release()}"
    uptime_seconds = time.time() - psutil.boot_time()
    uptime_hours = round(uptime_seconds / 3600, 2)

    
    stats = {
        "system": {
            "os": os_info,
            "uptime_hours": uptime_hours
        },
        "cpu": {
            "cores": cpu_cores,
            "usage_percent": cpu_percent
        },
        "ram": {
            "total_gb": ram_total,
            "used_gb": ram_used,
            "usage_percent": ram_percent
        },
        "disk": {
            "total_gb": disk_total,
            "used_gb": disk_used,
            "usage_percent": disk_percent
        }
    }

    # dictionary into a clean json file
    return jsonify(stats)

if __name__ == "__main__":
    app.run(debug=True, port=5000)