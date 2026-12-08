const BackButton_Admin = document.getElementById("BackButton");
const AddButton = document.getElementById("AddButton_Admin");
const Line_And_Sation_Btn = document.getElementById("AddLineButton");

BackButton_Admin.addEventListener("click", function () {
    
    window.location.href = "../index.html";
});

AddButton.addEventListener("click", function () {
    window.location.href = "./AddAlarm.html";
});

Line_And_Sation_Btn.addEventListener("click", function(){
    window.location.href = "./AddLineAndStation.html";
});

