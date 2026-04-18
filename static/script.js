let fileInput = document.getElementById("fileInput1");

// Preview image
fileInput.onchange = function () {
  let file = this.files[0];
  if (file) {
    document.getElementById("preview1").src = URL.createObjectURL(file);
  }
};

function upload() {
  let file = fileInput.files[0];

  if (!file) {
    alert("Please upload an image");
    return;
  }

  let formData = new FormData();
  formData.append("image", file); //  important (match Flask)

  fetch("/upload", {
    method: "POST",
    body: formData,
  })
    .then((res) => res.json())
    .then((data) => {
      if (data.error) {
        alert(data.error);
        return;
      }

      // show detection image
      // document.getElementById("output").src = "/static/" + data.image;
      document.getElementById("output").src =
        "/static/" + data.image + "?t=" + new Date().getTime();
      // show decision
      document.getElementById("decision").innerText =
        "Decision: " + data.decision;

      let defectText = "";
      let defectsBox = document.getElementById("defects");

      if (!data.defects || data.defects.length === 0) {
        defectText = "No Defect Detected!";
      } else {
        data.defects.forEach((d, i) => {
          defectText += `Defect ${i + 1} \n`;
          defectText += `Type: ${d.type}\n`;
          defectText += `Confidence: ${d.confidence}\n`;
          defectText += `Area: ${d.area_percent}%\n`;
          defectText += `Severity: ${d.severity}\n\n`;
        });
      }

      if (!data.defects || data.defects.length === 0) {
        defectsBox.style.display = "block";
        defectsBox.innerText = "No Defect Detected!";
      } else {
        defectsBox.style.display = "block";
        defectsBox.innerText = defectText;
      }

      document.getElementById("defects").innerText = defectText;
      // show severity
      if (data.defects.length > 0) {
        document.getElementById("severity").innerText =
          "Overall Severity: " + data.severity;
      } else {
        document.getElementById("severity").innerText = "No Defect Detected";
      }
      let severityEl = document.getElementById("severity");
      let decisionEl = document.getElementById("decision");

      // reset classes
      severityEl.className = "badge";
      decisionEl.className = "badge";

      // set text
      severityEl.innerText = data.severity;
      decisionEl.innerText = data.decision;

      // apply color classes
      severityEl.classList.add(data.severity.toLowerCase());
      decisionEl.classList.add(data.decision.toLowerCase());
    })
    .catch((err) => console.log(err));
}
