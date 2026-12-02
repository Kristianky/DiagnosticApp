const BackButton_Admin = document.getElementById("BackButton");


BackButton_Admin.addEventListener("click",function()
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

