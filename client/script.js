// Load all events when the page opens
fetch("http://localhost:5000/events")
  .then(response => response.json())
  .then(events => {
    events.forEach(renderEvent);
  })
  .catch(error => console.error("Error loading events:", error));

// Listen for form submission
document.querySelector("form").addEventListener("submit", (e) => {
  e.preventDefault();

  const titleInput = document.querySelector("#title");
  const title = titleInput.value.trim();

  // Simple front-end validation
  if (title === "") {
    alert("Please enter an event title.");
    return;
  }

  // Send the new event to the Flask server
  fetch("http://localhost:5000/events", {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({ title: title })
  })
    .then(response => response.json())
    .then(newEvent => {
      renderEvent(newEvent);

      // Clear the input field
      titleInput.value = "";
    })
    .catch(error => console.error("Error adding event:", error));
});

// Function to display an event on the page
function renderEvent(event) {
  const li = document.createElement("li");
  li.textContent = event.title;

  document.querySelector("#event-list").appendChild(li);
}