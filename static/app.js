
// Fetch summary data from Flask API
async function loadSummary() {

    const response = await fetch("/api/summary");
    const data = await response.json();

    document.getElementById("totalBooks").textContent =
        data.total_books;

    document.getElementById("averagePrice").textContent =
        "£" + data.average_price;

    document.getElementById("highestPrice").textContent =
        "£" + data.highest_price;

    document.getElementById("inStock").textContent =
        data.in_stock;
}


// Fetch all books

let allBooks = [];

// Fetch books from Flask API
async function loadBooks() {

    const response = await fetch("/api/books");

    if (!response.ok) {
        throw new Error("Unable to fetch books");
    }

    allBooks = await response.json();

    displayBooks(allBooks);

    createPriceChart(allBooks);
}


// Display books in table
function displayBooks(books) {

    const table = document.getElementById("booksTable");

    table.innerHTML = "";

    if (books.length === 0) {

        table.innerHTML = `
            <tr>
                <td colspan="4">No books found.</td>
            </tr>
        `;

    } else {

        books.forEach(book => {

            const row = document.createElement("tr");

            const values = [
                book.title,
                "£" + Number(book.price).toFixed(2),
                book.rating + " Stars",
                book.availability
            ];

            values.forEach(value => {

                const cell = document.createElement("td");

                cell.textContent = value;

                row.appendChild(cell);

            });

            table.appendChild(row);

        });

    }

    document.getElementById("resultCount").textContent =
        `Showing ${books.length} of ${allBooks.length} books`;
}


// Search and filter functionality
function applyFilters() {

    const searchValue =
        document.getElementById("searchInput")
        .value.toLowerCase().trim();

    const ratingValue =
        document.getElementById("ratingFilter").value;

    const sortValue =
        document.getElementById("sortPrice").value;


    let filteredBooks = allBooks.filter(book => {

        const matchesTitle =
            book.title.toLowerCase().includes(searchValue);

        const matchesRating =
            ratingValue === "all" ||
            book.rating === ratingValue;

        return matchesTitle && matchesRating;

    });


    // Sorting
    if (sortValue === "low") {

        filteredBooks.sort((a, b) => a.price - b.price);

    } else if (sortValue === "high") {

        filteredBooks.sort((a, b) => b.price - a.price);

    }


    displayBooks(filteredBooks);

}


// Connect controls to filtering
document.getElementById("searchInput")
    .addEventListener("input", applyFilters);

document.getElementById("ratingFilter")
    .addEventListener("change", applyFilters);

document.getElementById("sortPrice")
    .addEventListener("change", applyFilters);



function createPriceChart(books) {

    const topBooks = [...books]
        .sort((a, b) => b.price - a.price)
        .slice(0, 10);

    const canvas = document.getElementById("priceChart");

    if (window.priceChartInstance) {
        window.priceChartInstance.destroy();
    }

    window.priceChartInstance = new Chart(canvas, {

        type: "bar",

        data: {
            labels: topBooks.map(book =>
                book.title.length > 18
                    ? book.title.substring(0, 18) + "..."
                    : book.title
            ),

            datasets: [{
                label: "Price (£)",
                data: topBooks.map(book => book.price),
                backgroundColor: "#756BEA",
                borderRadius: 7,
                barThickness: 17
            }]
        },

        options: {
            responsive: true,
            maintainAspectRatio: false,

            plugins: {
                legend: {
                    display: false
                }
            },

            scales: {
                x: {
                    grid: { display: false }
                },

                y: {
                    beginAtZero: true,
                    grid: { color: "#f0f0f5" }
                }
            }
        }

    });
}


async function loadRatings() {

    const response = await fetch("/api/ratings");
    const ratings = await response.json();

    const canvas = document.getElementById("ratingChart");

    if (window.ratingChartInstance) {
        window.ratingChartInstance.destroy();
    }

    window.ratingChartInstance = new Chart(canvas, {

        type: "doughnut",

        data: {
            labels: Object.keys(ratings),

            datasets: [{
                data: Object.values(ratings),

                backgroundColor: [
                    "#756BEA",
                    "#36B8A6",
                    "#FFB45C",
                    "#F078A4",
                    "#69A7EF"
                ],

                borderWidth: 3,
                borderColor: "#ffffff",
                hoverOffset: 10
            }]
        },

        options: {
            responsive: true,
            maintainAspectRatio: false,

            plugins: {
                legend: {
                    position: "bottom",

                    labels: {
                        padding: 18,
                        usePointStyle: true,
                        font: {
                            family: "Inter",
                            size: 11
                        }
                    }
                }
            },

            cutout: "68%"
        }

    });
}



// Load all dashboard data
async function loadDashboard() {

    try {

        await Promise.all([
            loadSummary(),
            loadBooks(),
            loadRatings()
        ]);

        console.log("Dashboard loaded successfully!");

    }

    catch (error) {

        console.error("Dashboard error:", error);

        document.getElementById("booksTable").innerHTML =
            '<tr><td colspan="4">Unable to load data. Check Flask server and APIs.</td></tr>';

    }

}


// Start dashboard
loadDashboard();
