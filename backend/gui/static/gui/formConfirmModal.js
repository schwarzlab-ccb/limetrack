// This script fills the modal that pops up after clicking on submit
// with the input form data so a user can check and confirm their inputs

// Get the modal
var modal = document.getElementById("exampleModal");
var modalBody = document.getElementById("modalBody");

// Get the button that opens the modal
var btn = document.getElementById("modalButton");

const exampleModal = document.getElementById("exampleModal");
if (exampleModal) {
  exampleModal.addEventListener("show.bs.modal", (event) => {
    form = document.getElementById("start-of-form");
    formData = new FormData(form);

    labels = form.getElementsByTagName("label");
    const labelNames = [];
    for (let i = 0; i < labels.length; i++) {
      labelNames.push(labels[i].innerHTML.slice(0, -1));
    }
    // console.log(labelNames);

    // Update the modal's content.
    modalBody.innerHTML = "";
    //TODO: Boolean Fields need to be displayed if they are set on 'off' = False

    const tablediv = document.createElement("div");
    const table = document.createElement("table");
    table.className = "table table-light table-hover table-bordered";
    tablediv.appendChild(table);

    const thead = document.createElement("thead");
    const tbody = document.createElement("tbody");

    var sample_code = "";
    for (var pair of formData.entries()) {
      if (pair[0] != "csrfmiddlewaretoken") {
        // custom SATURN3 Sample Code
        // if you need a custom Sample Code Field you can handle how it is displayed
        // in the confirmation modal here
        if (JSON.parse(document.getElementById('custom_sample_code_script').textContent)
            && pair[0].includes(document.getElementById('sample_code_name_script').textContent))
          {
          if (pair[0].includes("saturn3_sample_code_")) {
              sample_code = sample_code.concat(pair[1].toString());

              if (
                pair[0] != "saturn3_sample_code_3" &&
                pair[0] != "saturn3_sample_code_6" &&
                pair[0] != "saturn3_sample_code_7"
              ) {
                sample_code = sample_code.concat("-");
              }

              if ("saturn3_sample_code_7" != pair[0]) {
                continue;
              }
              var name = "saturn3_sample_code";
              var value = sample_code;
            } 
          }
        else {
          var name = pair[0];
          var value = pair[1];
        }

        row = document.createElement("tr");
        row.className = "";
        row.innerHTML = `
          <td class=""> ${name} </td>
          <td>${value}</td>`;
        tbody.appendChild(row);
      }
      modalBody.appendChild(tablediv);
    }
    table.appendChild(thead);
    table.appendChild(tbody);
  });
}
