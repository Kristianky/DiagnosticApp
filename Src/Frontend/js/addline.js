import { Post_Data } from "./api.js";
import { Get } from "./api.js";

const Line_Selector = document.getElementById("LineSelect");
const Station_Selector = document.getElementById("StationSelect");
const Add_Button = document.getElementById("AddButton");
const Result_par = document.getElementById("AddLineResult");
const Add_Line_Input = document.getElementById("LineAddInput");
const Delete_Result_Par = document.getElementById("Delete_Result_Par");
const Delete_Btn = document.getElementById("Delete_Btn");
const Add_Staton_Button = document.getElementById("Add_Station_Button");
const Add_Station_Input = document.getElementById("StationAddInput");
const Add_Station_Name_Input = document.getElementById("Station_Name_Input");
const Add_Station_Result = document.getElementById("Result_Station_Adding");
const Change_Station_Name_Btn = document.getElementById("Change_Station_Button");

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
        const result = await Get("/GetLines");
        Line_Selector.innerHTML = "";

        for (const line of result.lines) {
            const option = document.createElement("option");
            option.value = line;
            option.textContent = line;
            Line_Selector.appendChild(option);
        }

        // Filling a select from JavaScript does not trigger a change event.
        await Get_Stations_For_Selector();
    }
    catch (error) {
        console.error(error);
    }
}

// A newer request must win if the user switches lines quickly.
let stationRequest = 0;

async function Get_Stations_For_Selector() {
    const request = ++stationRequest;
    const lineCode = Line_Selector.value;

    Station_Selector.disabled = true;
    Station_Selector.replaceChildren();

    if (!lineCode) {
        Station_Selector.add(new Option("Vyberte linku", ""));
        return;
    }

    Station_Selector.add(new Option("Načítavam stanice…", ""));

    try {
        const path = "/GetStations?line_code=" + encodeURIComponent(lineCode);
        const result = await Get(path);
        if (request !== stationRequest) return;

        if (result.stations.length === 0) {
            Station_Selector.replaceChildren(new Option("Na linke nie sú stanice", ""));
            return;
        }

        const placeholder = new Option("Vyberte stanicu", "");
        placeholder.hidden = true;
        Station_Selector.replaceChildren(placeholder);

        // Sort numerically and show only the station number.
        result.stations.sort((a, b) => a.number - b.number);
        for (const station of result.stations) {
            const option = document.createElement("option");
            option.value = station.id;
            option.textContent = `${station.number} - ${station.name}` ;
            Station_Selector.appendChild(option);
        }

        Station_Selector.disabled = false;
    }
    catch (error) {
        if (request !== stationRequest) return;
        Station_Selector.replaceChildren(new Option("Stanice sa nepodarilo načítať", ""));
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
        await Get_Stations_For_Selector();
    }
    catch (error) {
        Add_Station_Result.textContent = "Cannot reach the server.";
    }
}

async function Change_Station_Names () {
    const Data = {
        line_id: Line_Selector.value,
        number: Number(Station_Selector.value),
        name: Add_Station_Name_Input.value
    };
    try{
        const response = await Post_Data("/ChangeStationName",{ line_id: Data.line_id,
                                                       number: Data.number,
                                                       name: Data.name});
        Add_Station_Result.textContent = response;
        await Get_Stations_For_Selector();
    }    
    catch(error){
        Add_Station_Result.textContent = "Cannot reach the server.";
    }
}

Line_Selector.addEventListener("change", Get_Stations_For_Selector);
Delete_Btn.addEventListener("click", Delete_Line);
Add_Button.addEventListener("click", Add_Line);
Add_Staton_Button.addEventListener("click", Add_Station);
Change_Station_Name_Btn.addEventListener("click",Change_Station_Names)
Get_Lines_For_Selector();
