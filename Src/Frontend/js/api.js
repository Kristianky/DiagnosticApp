const API_URL = `http://${window.location.hostname}:8000`;

export async function getMessage() {

    const response = await fetch(`${API_URL}/hello`);

    if (!response.ok) {
        throw new Error(`HTTP error: ${response.status}`);
    }
    return await response.json();
};

export async function Post_Data(path,Data) {
    const response = await fetch(API_URL + path,
        {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(Data )
        });

    if (!response.ok) {
        throw new Error("HTTP error: ${response.status}");

    }

    const result = await response.json();

    return result.message;  
};

export async function Get(path) {
    const response = await fetch(API_URL + path);

    if (!response.ok) {
        throw new Error("HTTP error: ${response.status}");

    }

    const result = await response.json();

    return result.lines;
}


