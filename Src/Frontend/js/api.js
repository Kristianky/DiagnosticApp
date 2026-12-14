const API_URL = `http://${window.location.hostname}:8000`;

export async function getMessage() {

    const response = await fetch(`${API_URL}/hello`);

    if (!response.ok) {
        throw new Error(`HTTP error: ${response.status}`);
    }
    return await response.json();
};

export async function Add_Item_To_Database(Data) {
    const response = await fetch(API_URL + "/AddItem",
        {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ code: Data })
        });

    if (!response.ok) {
        throw new Error("HTTP error: ${response.status}");

    }

    const result = await response.json();

    return result.message;
};

export async function Get_Lines() {
    const response = await fetch(API_URL + "/GetItem");

    if (!response.ok) {
        throw new Error("HTTP error: ${response.status}");

    }

    const result = await response.json();

    return result.lines;
}

export async function Delete_Item_From_Database(Data) {
    const response = await fetch(API_URL + "/DeleteItem",
        {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ code: Data })
        });

    if (!response.ok) {
        throw new Error("HTTP error: ${response.status}");
    }

    const result = await response.json();

    return result.message;
}