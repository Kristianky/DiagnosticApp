import { Post_Data } from "./api.js";
import { Get } from "./api.js";

const Line_Selector = document.getElementById("LineSelect");
const Add_Button = document.getElementById("AddButton");
const Result_par = document.getElementById("AddLineResult");
const Add_Line_Input = document.getElementById("LineAddInput");
const Delete_Result_Par = document.getElementById("Delete_Result_Par");
const Delete_Btn = document.getElementById("Delete_Btn");
const Add_Staton_Button = document.getElementById("Add_Station_Button");
const Add_Station_Input = document.getElementById("StationAddInput");
const Add_Station_Name_Input = document.getElementById("Station_Name_Input");
const Add_Station_Result = document.getElementById("Result_Station_Adding");

async function Add_Line() {
    try {
        const Data = Add_Line_Input.value;
        const response = await Post_Data("/AddLine", { code: Data });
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
        const response = await Post_Data("/DeleteLine", { code: Data });
        Delete_Result_Par.textContent = response;
        Get_Lines_For_Selector();
    }
    catch (error) {
        Delete_Result_Par.textContent = "Cannor reach the server";
    }
}

async function Get_Lines_For_Selector() {
    try {
        const lines = await Get("/GetLines");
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

async function Add_Station() {
    const Data = {
        line_id: Line_Selector.value,
        number: Number(Add_Station_Input.value),
        name: Add_Station_Name_Input.value
    };
    try {
        const response = await Post_Data("/AddStation", { line_id: Data.line_id,
                                                       number: Data.number,
                                                       name: Data.name
         });
        Add_Station_Result.textContent = response;
    }
    catch (error) {
        Add_Station_Result.textContent = "Cannot reach the server.";
    }
}

Delete_Btn.addEventListener("click", Delete_Line);
Add_Button.addEventListener("click", Add_Line);
Add_Staton_Button.addEventListener("click", Add_Station);
Get_Lines_For_Selector();
