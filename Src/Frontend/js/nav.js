function setupBackButton(targetUrl)
{
    const button = document.getElementById("BackButton");
    if (button === null)
    {
        return;
    }

    button.addEventListener("click", function ()
    {
        window.location.href = targetUrl;
    });
}