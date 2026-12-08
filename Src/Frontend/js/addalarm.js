SaveBtn = document.getElementById("SaveBtn");
const TextArea = document.getElementById("destricptionIn");

function SaveFunc()
{
    const SaveText = TextArea.value;
    return SaveText;
}


SaveBtn.addEventListener("click",SaveFunc);