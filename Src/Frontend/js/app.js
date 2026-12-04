import {getMessage} from "./api.js";

//In this file we put together html elements and some actions
// export const APP = "app.js"
const Search_Button = document.getElementById("SearchButton");
const Result_Text = document.getElementById("SearchResult");
const AdminButton = document.getElementById("AdminButton");
const Text = document.getElementById("Test");

/** @type {HTMLInputElement} */
const Search_Input = document.getElementById("SearchInput");

const Search_Text = "";

//This func reacts for inputs from searchbtn and enter
function Search() {
    Result_Text.textContent = Search_Input.value;
    showMessage();
}

function OpenAdminLogin(){
    window.location.href = "HtmlPages/login.html";
}

//catching of events from searchbtn and enter
Search_Button.addEventListener("click", Search);
Search_Input.addEventListener("keydown",function(event){
    if(event.key != "Enter")
        return;
    Search();
});
//Catching event from AdminButton
AdminButton.addEventListener("click",OpenAdminLogin);

async function showMessage() {
    const data = await getMessage();
    Text.textContent = data.message;
}


