<script>
function openUpdateForm(id, name, material, quantity, sale, purchase) {
  document.getElementById("updateId").value = id;
  document.getElementById("updateName").value = name;
  document.getElementById("updateMaterial").value = material;
  document.getElementById("updateQuantity").value = quantity;
  document.getElementById("updateSale").value = sale;
  document.getElementById("updatePurchase").value = purchase;
  document.getElementById("updateForm").style.display = 'block';
}

function submitUpdate() {
  const id = document.getElementById("updateId").value;
  const data = {
    Item_name: document.getElementById("updateName").value,
    Material: document.getElementById("updateMaterial").value,
    Quantity: document.getElementById("updateQuantity").value,
    Sale: document.getElementById("updateSale").value,
    Purchase: document.getElementById("updatePurchase").value
  };

  fetch(`/update/${id}`, {
    method: "PATCH",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data)
  })
  .then(response => response.json())
  .then(result => {
    alert(result.message || "Update failed");
    location.reload();  // Refresh page to see changes
  });
}
</script>
