document
.getElementById("audioUpload")
.addEventListener(
    "change",
    function(){

        if(this.files.length){

            document
            .getElementById("fileName")
            .innerText =
            this.files[0].name;
        }
    }
);

async function runAnalysis() {

    const fileInput =
        document.getElementById("audioUpload");

    if (!fileInput.files.length) {

        alert(
            "Please upload an audio file"
        );

        return;
    }

    const formData =
        new FormData();

    formData.append(
        "audio",
        fileInput.files[0]
    );

    document
        .getElementById("verdict")
        .innerText =
        "Analyzing...";

    try {

        const response =
            await fetch(
                "/analyze",
                {
                    method: "POST",
                    body: formData
                }
            );

        const data =
            await response.json();

        document
            .getElementById("verdict")
            .innerText =
            data.verdict;

        document
            .getElementById("confidence")
            .innerText =
            data.confidence + "%";

    }
    catch(error){

        console.error(error);

        alert(
            "Analysis Failed"
        );
    }
}