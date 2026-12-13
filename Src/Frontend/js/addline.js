import { Add_Item_To_Database } from "./api.js";

const LineSelector = document.getElementById("LineSelect");
const option = document.createElement("option");
const AddButton = document.getElementById("AddButton");
const Resultp = document.getElementById("AddLineResult");

option.value = "SAB2";
option.textContent = "SAB2";

LineSelector.appendChild(option);

async function Add_Line()
{
    try
    {
        const response = await Add_Item_To_Database("SAB-2");
        Resultp.textContent = response;
    }
    catch (error)
    {
        Resultp.textContent = "Cannot reach the server.";
    }
}

AddButton.addEventListener("click", Add_Line);

