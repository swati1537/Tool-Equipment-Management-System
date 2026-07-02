const baseURL = "http://127.0.0.1:5000";

async function fetchEquipment() {
  const res = await fetch(`${baseURL}/equipment`);
  const data = await res.json();
  const table = document.querySelector("#equipmentTable tbody");
  table.innerHTML = "";

  data.table_data.forEach(eq => {
    const row = `<tr>
      <td>${eq.EQUIPMENT_ID}</td>
      <td>${eq.EQUIPMENT_NAME}</td>
      <td>${eq.EQUIPMENT_TYPE}</td>
      <td>${eq.RENTAL_RATE_PER_DAY}</td>
      <td>${eq.AVAILABILITY_STATUS}</td>
    </tr>`;
    table.innerHTML += row;
  });
}

async function addEquipment() {
  const payload = {
    equipment_id: document.getElementById("eid").value,
    equipment_name: document.getElementById("ename").value,
    equipment_type: document.getElementById("etype").value,
    rental_rate: document.getElementById("erate").value,
    availability_status: document.getElementById("estatus").value
  };

  const res = await fetch(`${baseURL}/equipment/add`, {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify(payload)
  });
  const data = await res.json();
  alert(data.message);
  fetchEquipment();
}

async function updateStatusFunc() {
  const id = document.getElementById("updateId").value;
  const status = document.getElementById("updateStatus").value;

  const res = await fetch(`${baseURL}/equipment/update/${id}`, {
    method: "PUT",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({availability_status: status})
  });
  const data = await res.json();
  alert(data.message);
  fetchEquipment();
}
