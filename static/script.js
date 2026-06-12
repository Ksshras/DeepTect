async function runAnalysis(){

    let file =
    document.getElementById(
        "audioUpload"
    ).files[0];

    let formData =
    new FormData();

    formData.append(
        "audio",
        file
    );

    let response =
    await fetch(
        "/analyze",
        {
            method:"POST",
            body:formData
        }
    );

    let data =
    await response.json();

    document.getElementById(
        "result"
    ).innerHTML =

    `
    <h1>${data.verdict}</h1>
    <h2>${data.confidence}%</h2>
    `;
}