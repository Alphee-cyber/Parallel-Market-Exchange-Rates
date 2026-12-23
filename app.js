fetch('data/rates.csv')
    .then(response => response.text())
    .then(csvText => {
        const rowData = csvText.split('\n');
        processcsv(rowData);
    });

function processcsv(rowData) {
    const headers = rowData.at(0);
    console.log("Headers: ", headers);

    const container = document.getElementById("rates-body");

    rowData.forEach((row, index) => {
        if (index > 0 && row.trim() !== '') {
            const cells = row.split(',');
            console.log(`Row ${index}:`, cells);

            const newRow = document.createElement('tr');

            cells.forEach((content) => {
                const newCell = document.createElement('td');
                newCell.textContent = content.trim();
                newRow.appendChild(newCell);
            });

            container.appendChild(newRow);
        }
    });
}
