async function uploadFile() {
    const fileInput = document.getElementById("fileInput");
    const file = fileInput.files[0];

    if (!file) {
        alert("Please select a CSV file");
        return;
    }

    const formData = new FormData();
    formData.append("file", file);

    const response = await fetch("/clean-data", {
        method: "POST",
        body: formData
    });

    const data = await response.json();

    if (data.error) {
        alert(data.error);
        return;
    }

    displayTable(data);
}

function displayTable(data) {
    const table = document.getElementById("resultTable");
    table.innerHTML = "";

    const headers = Object.keys(data[0]);
    let headerRow = "<tr>" + headers.map(h => `<th>${h}</th>`).join("") + "</tr>";
    table.innerHTML += headerRow;

    data.forEach(row => {
        let rowHTML = "<tr>" + headers.map(h => `<td>${row[h]}</td>`).join("") + "</tr>";
        table.innerHTML += rowHTML;
    });
}
