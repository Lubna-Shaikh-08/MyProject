async function loadEmployees() {
  const res = await fetch("/api/employees");
  const data = await res.json();
  const rows = document.getElementById("rows");
  rows.innerHTML = "";

  data.forEach(e => {
    rows.innerHTML += `
      <tr>
        <td>${e.id}</td>
        <td>${e.name}</td>
        <td>${e.email}</td>
        <td>${e.department}</td>
        <td>${e.salary}</td>
        <td><button onclick="deleteEmp(${e.id})">Delete</button></td>
      </tr>`;
  });
}

async function addEmployee() {
  const payload = {
    name: document.getElementById("name").value,
    email: document.getElementById("email").value,
    department: document.getElementById("department").value,
    salary: Number(document.getElementById("salary").value)
  };

  const res = await fetch("/api/employees", {
    method: "POST",
    headers: {"Content-Type":"application/json"},
    body: JSON.stringify(payload)
  });

  const msg = document.getElementById("msg");
  if (res.ok) {
    msg.innerText = "✅ Employee added!";
    loadEmployees();
  } else {
    const err = await res.json();
    msg.innerText = "❌ Error: " + (err.detail || "Failed");
  }
}

async function deleteEmp(id) {
  await fetch(`/api/employees/${id}`, { method: "DELETE" });
  loadEmployees();
}

document.getElementById("addBtn").addEventListener("click", addEmployee);
document.getElementById("refreshBtn").addEventListener("click", loadEmployees);

loadEmployees();