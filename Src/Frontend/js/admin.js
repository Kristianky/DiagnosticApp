const AddButton = document.getElementById("AddButton_Admin");
const Line_And_Sation_Btn = document.getElementById("AddLineButton");

setupBackButton("../index.html");

AddButton.addEventListener("click", function () {
    window.location.href = "./AddAlarm.html";
});

Line_And_Sation_Btn.addEventListener("click", function(){
    window.location.href = "./AddLineAndStation.html";
});

