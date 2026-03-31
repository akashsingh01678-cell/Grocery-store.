const API_BASE = "http://127.0.0.1:5000";

const productsList = document.getElementById("productsList");
const uomList = document.getElementById("uomList");
const ordersList = document.getElementById("ordersList");
const productMessage = document.getElementById("productMessage");

async function getJson(url) {
  const res = await fetch(url);
  if (!res.ok) throw new Error(`Request failed: ${res.status}`);
  return res.json();
}

function renderList(listEl, items, mapper) {
  listEl.innerHTML = "";
  if (!items || items.length === 0) {
    const li = document.createElement("li");
    li.textContent = "No data found";
    listEl.appendChild(li);
    return;
  }
  items.forEach((item) => {
    const li = document.createElement("li");
    li.textContent = mapper(item);
    listEl.appendChild(li);
  });
}

async function loadProducts() {
  try {
    const products = await getJson(`${API_BASE}/getProducts`);
    renderList(
      productsList,
      products,
      (p) => `${p.product_id} - ${p.name} (${p.unit_type}) - ${p.price}`
    );
  } catch (err) {
    renderList(productsList, [{ error: err.message }], (e) => `Error: ${e.error}`);
  }
}

async function loadUom() {
  try {
    const uom = await getJson(`${API_BASE}/getUOM`);
    renderList(uomList, uom, (u) => `${u.uom_id} - ${u.uom_name}`);
  } catch (err) {
    renderList(uomList, [{ error: err.message }], (e) => `Error: ${e.error}`);
  }
}

async function loadOrders() {
  try {
    const orders = await getJson(`${API_BASE}/getAllOrders`);
    renderList(
      ordersList,
      orders,
      (o) => `Order ${o.order_id} - ${o.customer_name} - Total ${o.total}`
    );
  } catch (err) {
    renderList(ordersList, [{ error: err.message }], (e) => `Error: ${e.error}`);
  }
}

async function insertProduct(event) {
  event.preventDefault();
  productMessage.textContent = "";

  const payload = {
    name: document.getElementById("name").value.trim(),
    category_id: Number(document.getElementById("category_id").value),
    description: document.getElementById("description").value.trim(),
    brand: document.getElementById("brand").value.trim(),
    unit_type: document.getElementById("unit_type").value.trim(),
    price: Number(document.getElementById("price").value),
    stock: Number(document.getElementById("stock").value || 0),
  };

  try {
    const body = new URLSearchParams();
    body.append("data", JSON.stringify(payload));

    const res = await fetch(`${API_BASE}/insertProduct`, {
      method: "POST",
      headers: { "Content-Type": "application/x-www-form-urlencoded" },
      body: body.toString(),
    });
    const result = await res.json();

    if (!res.ok) throw new Error(JSON.stringify(result));
    productMessage.textContent = `Inserted product successfully. ID: ${result.product_id}`;
    await loadProducts();
  } catch (err) {
    productMessage.textContent = `Insert failed: ${err.message}`;
  }
}

document.getElementById("productForm").addEventListener("submit", insertProduct);
document.getElementById("refreshProducts").addEventListener("click", loadProducts);
document.getElementById("refreshUom").addEventListener("click", loadUom);
document.getElementById("refreshOrders").addEventListener("click", loadOrders);

loadProducts();
loadUom();
loadOrders();
