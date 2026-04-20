let chart;

async function loadData() {
    const res = await fetch("http://127.0.0.1:8000/alerts/");
    const data = await res.json();

    const counts = data.log_counts;

    const info = counts.INFO || 0;
    const warning = counts.WARNING || 0;
    const error = counts.ERROR || 0;

    // Update cards
    document.getElementById("infoCount").textContent = info;
    document.getElementById("warningCount").textContent = warning;
    document.getElementById("errorCount").textContent = error;

    updateChart([info, warning, error]);
    updateAlerts(data.alerts);
}

function updateChart(values) {
    const ctx = document.getElementById("logChart").getContext("2d");

    if (chart) chart.destroy();

    chart = new Chart(ctx, {
        type: "bar",
        data: {
            labels: ["INFO", "WARNING", "ERROR"],
            datasets: [{
                data: values
            }]
        },
        options: {
            plugins: {
                legend: { display: false }
            }
        }
    });
}

function updateAlerts(alerts) {
    const container = document.getElementById("alertList");
    container.innerHTML = "";

    if (alerts.length === 0) {
        container.innerHTML = `<p class="no-alert">No issues detected</p>`;
        return;
    }

    alerts.forEach(alert => {
        const div = document.createElement("div");
        div.className = "alert";
        div.textContent = alert.message;
        container.appendChild(div);
    });
}

loadData();