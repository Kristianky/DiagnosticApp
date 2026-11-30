const Search_Button = document.getElementById("SearchButton");
const Result_Text = document.getElementById("SearchResult");
/** @type {HTMLInputElement} */
const Search_Input = document.getElementById("SearchInput");
const Search_Text = "";

Search_Button.addEventListener("click", function () {

    
    Result_Text.textContent = Search_Input.value;
});