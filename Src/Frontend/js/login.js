BackButton = document.getElementById("LoginBackButton");
LoginSubmit = document.getElementById("LoginSubmitForm");
const LoginID = document.getElementById("UserID");
const LoginPasword = document.getElementById("UserPasword");

BackButton.addEventListener("click", function () {
    if (history.length > 1) {
        history.back();
    }
    else {
        window.location.href = "index.html";
    }

});

LoginSubmit.addEventListener("submit", (event) => {
    event.preventDefault();
    if (LoginID.value != "admin") {
        return 0;
    }
    if(LoginPasword.value != "1234")
    {
        return 1;
    }
    else {
        window.location.href = "Admin.html";
    }
});

