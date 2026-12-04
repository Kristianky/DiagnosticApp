const BackButton_Admin = document.getElementById("BackButton");
const AddButton = document.getElementById("AddButton_Admin");

BackButton_Admin.addEventListener("click", function () {
    
    window.location.href = "../index.html";
});

AddButton.addEventListener("click", function () {
    window.location.href = "./AddAlarm.html";
});

