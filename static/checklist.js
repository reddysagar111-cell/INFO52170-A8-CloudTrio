const checklistItems = document.querySelectorAll(".checklist-item");
const progressText = document.getElementById("progress-text");
const progressBar = document.getElementById("progress-bar");

function updateProgress() {
    const completedItems = document.querySelectorAll(
        ".checklist-item:checked"
    ).length;

    const totalItems = checklistItems.length;
    const percentage = Math.round((completedItems / totalItems) * 100);

    progressBar.value = completedItems;
    progressText.textContent =
        `${completedItems} of ${totalItems} activities completed — ` +
        `${percentage}%`;
}

checklistItems.forEach((item) => {
    item.addEventListener("change", updateProgress);
});
