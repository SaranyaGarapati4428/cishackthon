let chart;
let labels = [];
let cpuData = [];

function fetchData() {
    fetch('/systems')
    .then(res => res.json())
    .then(data => {
        let table = document.getElementById("systemTable");
        table.innerHTML = `
        <tr>
            <th>System</th>
            <th>CPU</th>
            <th>Memory</th>
            <th>Disk</th>
            <th>Health</th>
            <th>Status</th>
        </tr>`;

        data.forEach(system => {
            let row = table.insertRow();
            row.className = system.alert;

            row.insertCell(0).innerText = system.name;
            row.insertCell(1).innerText = system.cpu + "%";
            row.insertCell(2).innerText = system.memory + "%";
            row.insertCell(3).innerText = system.disk + "%";
            row.insertCell(4).innerText = system.health;
            row.insertCell(5).innerText = system.alert;

            // chart data
            labels.push(system.name);
            cpuData.push(system.cpu);
        });

        updateChart();
    });
}

function updateChart() {
    if (chart) chart.destroy();

    chart = new Chart(document.getElementById('cpuChart'), {
        type: 'bar',
        data: {
            labels: labels,
            datasets: [{
                label: 'CPU Usage',
                data: cpuData
            }]
        }
    });
}

setInterval(fetchData, 5000);
fetchData();