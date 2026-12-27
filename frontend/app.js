const form = document.getElementById("result-form");
const rollNumberInput = document.getElementById("roll-no");
const status = document.getElementById("status");

form.addEventListener("submit", async (event) => {
    event.preventDefault();

    const rollNumber = rollNumberInput.value.trim();

    if (rollNumber === "") {
        status.textContent = "Please enter a roll number.";
        return;
    }

    status.textContent = "Loading...";

    try {
        const url =
            "http://127.0.0.1:8000/results/?roll_no=" +
            encodeURIComponent(rollNumber);

        const response = await fetch(url, {
            method: "POST"
        });

        if (!response.ok) {
            throw new Error("Server returned status " + response.status);
        }

        const result = await response.json();

        if (result === null) {
            status.textContent = "No student found.";
            return;
        }

        status.textContent =
            "Name: " + result.name +
            " | Roll number: " + result.roll_no +
            " | Marks: " + result.marks;
    } catch (error) {
        status.textContent = "Could not load the result: " + error.message;
    }
});

