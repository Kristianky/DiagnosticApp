BackButton = document.getElementById("LoginBackButton");
LoginSubmit = document.getElementById("LoginSubmitForm");
par = document.getElementById("par");

BackButton.addEventListener("click",function()
{
    if (history.length > 1)
    {
        history.back();
    }
    else
    {
        window.location.href = "index.html";  
    }

});

LoginSubmit.addEventListener("submit",(event) => 
{
    event.preventDefault();
    window.location.href = "Admin.html";
});

