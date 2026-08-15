const inputForm = document.getElementById("inputForm");

function checkComplete() {
	let progName = document.getElementById("prog_name").value;
	let hostInst = document.getElementById("host_inst").value;
	let state = document.getElementById("state").value;
	// let resType = document.getElementById("residency_type").value;
	let specialty = document.getElementById("specialty").value;
	let website = document.getElementById("website").value;
	let protectedTime = document.getElementById("protectedTime").value;
	let contactOneEmail = document.getElementById("email-0").value;
	let noContactsCheck = document.getElementById("noContactsCheck");
	let reviewCheck = document.getElementById("reviewFlag");

	let submitButton = document.getElementById("submitButton");
	// Check for full form completion
	if (
		progName.length > 0 &&
		hostInst.length > 0 &&
		state !== "State" &&
		// resType !== "Select a Program Type" &&
		specialty !== "Select a Residency Type" &&
		website.length > 0 &&
		protectedTime.length > 0 &&
		(contactOneEmail.length > 0 || noContactsCheck.checked)
	) {
		submitButton.disabled = false;
	} else {
		submitButton.disabled = true;
	}

	// Check to show/hide guarunteed fellowship
	let fellowCheck = document.getElementById("fellowCheck").checked;
	let fellowDescriptionArea = document.getElementById("fellowshipDescriptionArea");
	if (fellowCheck) {
		fellowDescriptionArea.classList.remove("d-none");
	} else {
		fellowDescriptionArea.classList.add("d-none");
	}

	// Check for adding other program type
	let progOtherCheck = document.getElementById("progOtherCheck");
	let progOther = document.getElementById("progOther");

	if (progOtherCheck.checked) {
		progOther.classList.remove("d-none")
	} else {
		progOther.classList.add("d-none")
	}

	// Check for adding other specialty type
	let specialtyType = document.getElementById("specialty");
	let specialtyOther = document.getElementById("specialtyOther");

	if (specialtyType.value == "Other") {
		specialtyOther.classList.remove("d-none");
		console.log('rm');
	} else {
		specialtyOther.classList.add("d-none");
	}

}
inputForm.addEventListener("click", checkComplete);
inputForm.addEventListener("input", checkComplete);
inputForm.addEventListener("change", checkComplete);

var rowCounter = 0;


function addRow() {
	rowCounter++;

	// Create wrapper div
	let row = document.createElement("div");
	row.className = "row mb-2";

	row.innerHTML = `
		<input type="hidden" id="advisorRow-${rowCounter}" name="advisorRow-${rowCounter}"/>
		<div class="col">
			<input type="text" class="form-control" placeholder="Name" id="name-${rowCounter}" name="name-${rowCounter}" />
		</div>
		<div class="col">
			<input type="text" class="form-control" placeholder="Email" id="email-${rowCounter}" name="email-${rowCounter}" />
		</div>
		<div class="col">
			<select class="form-control" id="advisorType-${rowCounter}" name="advisorType-${rowCounter}">
				<option value="" disabled selected hidden>Select a Category</option>
				<option>Program Director</option>
				<option>Program Administrator</option>
				<option>Other</option>
			</select>
		</div>
		<div class="col-1 d-flex align-items-center justify-content-center">
			<!-- Optional: Add a delete button here -->
		</div>
	`;

	document.getElementById("advisorForm").appendChild(row);
}
