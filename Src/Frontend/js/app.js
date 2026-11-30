//In this file we put together html elements and some actions
export const APP = "app.js"
const Search_Button = document.getElementById("SearchButton");
const Result_Text = document.getElementById("SearchResult");

/** @type {HTMLInputElement} */
const Search_Input = document.getElementById("SearchInput");

const Search_Text = "";

function Search() {
    Result_Text.textContent = Search_Input.value;
}

Search_Button.addEventListener("click", Search);
Search_Input.addEventListener("keydown",function(event){
    if(event.key != "Enter")
        return;
    Search();
});