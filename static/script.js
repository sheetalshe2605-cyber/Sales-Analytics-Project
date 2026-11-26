// Currency formatting
function money(value) {

    return "₹" +
        Number(value || 0)
        .toLocaleString("en-IN");
}



// ============================
// SUMMARY
// ============================

fetch("/api/summary")

    .then(response => response.json())

    .then(data => {

        document.getElementById(
            "totalSales"
        ).innerText =
            money(data.total_sales);


        document.getElementById(
            "totalProfit"
        ).innerText =
            money(data.total_profit);


        document.getElementById(
            "totalQuantity"
        ).innerText =
            Number(data.total_quantity)
            .toLocaleString("en-IN");


        document.getElementById(
            "totalOrders"
        ).innerText =
            Number(data.total_orders)
            .toLocaleString("en-IN");


        document.getElementById(
            "avgMargin"
        ).innerText =
            Number(data.avg_margin)
            .toFixed(2) + "%";

    });



// ============================
// MONTHLY SALES
// ============================

fetch("/api/monthly-sales")

    .then(response => response.json())

    .then(data => {

        const labels =
            data.map(item => item.month);

        const values =
            data.map(item => item.total_sales);


        new Chart(

            document.getElementById(
                "monthlyChart"
            ),

            {

                type: "line",

                data: {

                    labels: labels,

                    datasets: [

                        {

                            label: "Sales",

                            data: values,

                            tension: 0.3

                        }

                    ]

                },

                options: {

                    responsive: true,

                    maintainAspectRatio: false

                }

            }

        );

    });



// ============================
// CATEGORY CHART
// ============================

fetch("/api/category-sales")

    .then(response => response.json())

    .then(data => {

        const labels =
            data.map(item => item.Category);

        const values =
            data.map(item => item.total_sales);


        new Chart(

            document.getElementById(
                "categoryChart"
            ),

            {

                type: "bar",

                data: {

                    labels: labels,

                    datasets: [

                        {

                            label: "Sales",

                            data: values

                        }

                    ]

                },

                options: {

                    responsive: true,

                    maintainAspectRatio: false

                }

            }

        );

    });



// ============================
// REGION CHART
// ============================

fetch("/api/region-sales")

    .then(response => response.json())

    .then(data => {

        const labels =
            data.map(item => item.Region);

        const values =
            data.map(item => item.total_sales);


        new Chart(

            document.getElementById(
                "regionChart"
            ),

            {

                type: "doughnut",

                data: {

                    labels: labels,

                    datasets: [

                        {

                            label: "Sales",

                            data: values

                        }

                    ]

                },

                options: {

                    responsive: true,

                    maintainAspectRatio: false

                }

            }

        );

    });



// ============================
// PRODUCT TABLE
// ============================

fetch("/api/products")

    .then(response => response.json())

    .then(data => {

        const table =
            document.getElementById(
                "productTable"
            );


        data.forEach(row => {

            const tr =
                document.createElement("tr");


            tr.innerHTML = `

                <td>
                    ${row.Product}
                </td>

                <td>
                    ${money(row.total_sales)}
                </td>

                <td>
                    ${money(row.total_profit)}
                </td>

                <td>
                    ${Number(
                        row.total_quantity
                    ).toLocaleString("en-IN")}
                </td>

            `;


            table.appendChild(tr);

        });

    });



// ============================
// SALES RECORDS
// ============================

fetch("/api/sales")

    .then(response => response.json())

    .then(data => {

        const table =
            document.getElementById(
                "salesTable"
            );


        data.forEach(row => {

            const tr =
                document.createElement("tr");


            tr.innerHTML = `

                <td>
                    ${row.Date}
                </td>

                <td>
                    ${row.Product}
                </td>

                <td>
                    ${row.Category}
                </td>

                <td>
                    ${row.Region}
                </td>

                <td>
                    ${money(row.Sales)}
                </td>

                <td>
                    ${money(row.Profit)}
                </td>

                <td>
                    ${Number(
                        row.Profit_Margin
                    ).toFixed(2)}%
                </td>

            `;


            table.appendChild(tr);

        });

    });