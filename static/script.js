// Eine Funktion, die die Daten vom Python-Server holt
async function fetchStats() {

    const statusEl = document.getElementById('connection-status');

    try {
        // open api route
        const response = await fetch('/stats');
        const data = await response.json();

        // fetch cpu values
        document.getElementById('cpu-value').textContent = data.cpu.usage_percent + '%';
        document.getElementById('cpu-cores').textContent = 'Cores: ' + data.cpu.cores;

        // fetch ram values
        document.getElementById('ram-value').textContent = data.ram.usage_percent + '%';
        document.getElementById('ram-details').textContent = 
            data.ram.used_gb + ' / ' + data.ram.total_gb + ' GB';

        // fetch disk values
        document.getElementById('disk-value').textContent = data.disk.usage_percent + '%';
        document.getElementById('disk-details').textContent = 
            data.disk.used_gb + ' / ' + data.disk.total_gb + ' GB';

        // fetch system infos
        document.getElementById('sys-os').textContent = data.system.os;
        document.getElementById('sys-uptime').textContent = data.system.uptime_hours;

        statusEl.textContent = "+ LIVE";
        statusEl.classList.remove("offline");

    } catch (error) {
        console.error("Error while fetching system informations:", error);
        statusEl.textContent = "- OFFLINE";
        statusEl.classList.add("offline");
    }
}

// > Site loads
document.addEventListener("DOMContentLoaded", () => {
    fetchStats(); // > Fetch stats immediately
    setInterval(fetchStats, 2000); // fetch again every 2 secs (2000 ms)
});