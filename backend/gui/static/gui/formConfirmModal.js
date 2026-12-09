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

    var custom_sample_code = JSON.parse(document.getElementById('custom_sample_code_script').textContent)
    var sample_code_name = JSON.parse(document.getElementById('sample_code_name_script').textContent)
    var sample_code = "";
    
    const pairs = Array.from(formData.entries());
    for (i=0; i < pairs.length; i++){
      pair = pairs[i]
      if (pair[0] != "csrfmiddlewaretoken") {
        if (custom_sample_code && pair[0].includes(sample_code_name))
          {
            sample_code = customSampleCodeString(sample_code, sample_code_name, pair)
            if (i + 1 < pairs.length && pairs[i + 1][0].includes(sample_code_name)){
              continue
            }
            var name = sample_code_name
            var value = sample_code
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
