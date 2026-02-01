function runAI() {
    fetch("/ai-data")
        .then(response => response.json())
        .then(data => {
            document.getElementById("moisture").innerText = data.moisture;
            document.getElementById("temperature").innerText = data.temperature;
            document.getElementById("weather").innerText = data.weather;
            document.getElementById("rain").innerText = data.rain;
            document.getElementById("irrigation").innerText = data.irrigation;
            document.getElementById("crop").innerText = data.crop;
        })
        .catch(error => console.error("Error fetching data:", error));
}
