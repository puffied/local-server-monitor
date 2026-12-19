

## Features
- Live tracking of CPU, RAM, and Disk usage
- Auto-updates every 2 seconds (no page reloads)
- Automatic OS detection with dynamic color coding (e.g., Arch Blue, Ubuntu Orange)
- Live system status indicator (ONLINE/OFFLINE)
- Clean, modern dark-mode UI
- JSON API endpoint (`/stats`) for raw system data

## How It Works
1. The Python backend uses the `psutil` library to read live system metrics (CPU cores, RAM usage, Disk space).
2. Flask renders the frontend template and passes the detected OS name and its corresponding hex color.
3. A JavaScript function (`fetch()`) polls the `/stats` API endpoint every 2 seconds.
4. The UI dynamically updates the DOM with the latest values without ever refreshing the browser.

## Usage
terminal:

pip install flask psutil
python app.py


Then open your browser at: http://localhost:5000/ to view your live dashboard!

## JSON API
If you want to use the raw data for other scripts or tools, you can access it at:
http://localhost:5000/stats

