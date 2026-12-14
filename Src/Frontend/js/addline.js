import { Add_Item_To_Database } from "./api.js";
import { Get_Lines } from "./api.js";
import { Delete_Item_From_Database } from "./api.js";

const Line_Selector = document.getElementById("LineSelect");
const Add_Button = document.getElementById("AddButton");
const Result_par = document.getElementById("AddLineResult");
const Add_Line_Input = document.getElementById("LineAddInput");
const Delete_Result_Par = document.getElementById("Delete_Result_Par");
const Delete_Btn = document.getElementById("Delete_Btn");

async function Add_Line() {
    try {
        const Data = Add_Line_Input.value;
        const response = await Add_Item_To_Database(Data);
        Result_par.textContent = response;
        Get_Lines_For_Selector();
    }
    catch (error) {
        Result_par.textContent = "Cannot reach the server.";
    }
}

async function Delete_Line() {
    try {
        const Data = Line_Selector.value;
        const response = await Delete_Item_From_Database(Data);
        Delete_Result_Par.textContent = response;
        Get_Lines_For_Selector();
    }
    catch (error) {
        Delete_Result_Par.textContent = "Cannor reach the server";
    }
}

async function Get_Lines_For_Selector() {
    try {
        const lines = await Get_Lines();
        Line_Selector.innerHTML = "";

        for (const line of lines) {
            const option = document.createElement("option");
            option.value = line;
            option.textContent = line;
            Line_Selector.appendChild(option);
        }
    }
    catch (error) {
        console.error(error);
    }
}

Delete_Btn.addEventListener("click", Delete_Line);
Add_Button.addEventListener("click", Add_Line);
Get_Lines_For_Selector();
