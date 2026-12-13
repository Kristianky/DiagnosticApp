const API_URL = "http://127.0.0.1:8000";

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
        headers: {"Content-Type": "aplication/json"},
        body: JSON.stringify({Data: Data})
    });
    return response.Data;
};