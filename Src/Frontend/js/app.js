//In this file we put together html elements and some actions
// export const APP = "app.js"
const Search_Button = document.getElementById("SearchButton");
const Result_Text = document.getElementById("SearchResult");
const AdminButton = document.getElementById("AdminButton");


/** @type {HTMLInputElement} */
const Search_Input = document.getElementById("SearchInput");

const Search_Text = "";

//This func reacts for inputs from searchbtn and enter
function Search() {
    Result_Text.textContent = Search_Input.value;
}

function OpenAdminPage(){
    window.location.href = "HtmlPages/Admin.html";
}

//catching of events from searchbtn and enter
Search_Button.addEventListener("click", Search);
Search_Input.addEventListener("keydown",function(event){
    if(event.key != "Enter")
        return;
    Search();
});
//Catching event from AdminButton
AdminButton.addEventListener("click",OpenAdminPage);



