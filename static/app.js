// === STATE & ELEMENTS ===
const API_URL = "http://localhost:8000";
let currentObatId = null;

const tableBody = document.getElementById("obatTableBody");
const modal = document.getElementById("modalObat");
const form = document.getElementById("formObat");

// === CRUD LOGIC ===
async function fetchObat() {
    try {
        const response = await fetch(`${API_URL}/obat/`);
        const data = await response.json();
        renderTable(data);
    } catch (error) {
        console.error("Gagal mengambil data:", error);
    }
}

function renderTable(data) {
    tableBody.innerHTML = "";
    if (data.length === 0) {
        tableBody.innerHTML = `<tr><td colspan="6" style="text-align: center; color: var(--text-muted)">Belum ada data obat.</td></tr>`;
        return;
    }

    data.forEach(item => {
        const tr = document.createElement("tr");
        tr.innerHTML = `
            <td><strong>#${item.id}</strong></td>
            <td>${item.nama}<br><small style="color: var(--text-muted)">${item.deskripsi || '-'}</small></td>
            <td><span class="badge">${item.kategori}</span></td>
            <td><strong>${item.stok}</strong> unit</td>
            <td>Rp ${item.harga.toLocaleString('id-ID')}</td>
            <td>
                <button class="btn-action btn-edit" onclick="openModalEdit(${item.id}, '${item.nama}', '${item.kategori}', ${item.stok}, ${item.harga}, '${item.deskripsi || ''}')"><i class="ph-fill ph-pencil-simple"></i></button>
                <button class="btn-action btn-delete" onclick="deleteObat(${item.id})"><i class="ph-fill ph-trash"></i></button>
            </td>
        `;
        tableBody.appendChild(tr);
    });
}

// Modal Handlers
document.getElementById("btnTambahObat").onclick = () => {
    currentObatId = null;
    form.reset();
    document.getElementById("modalTitle").innerText = "Tambah Obat Baru";
    modal.classList.add("active");
};

document.getElementById("btnCloseModal").onclick = (e) => {
    e.preventDefault();
    modal.classList.remove("active");
};

function openModalEdit(id, nama, kategori, stok, harga, deskripsi) {
    currentObatId = id;
    document.getElementById("inputNama").value = nama;
    document.getElementById("inputKategori").value = kategori;
    document.getElementById("inputStok").value = stok;
    document.getElementById("inputHarga").value = harga;
    document.getElementById("inputDeskripsi").value = deskripsi;
    
    document.getElementById("modalTitle").innerText = "Edit Obat #" + id;
    modal.classList.add("active");
}

// Save Data (Create / Update)
form.onsubmit = async (e) => {
    e.preventDefault();
    
    const payload = {
        nama: document.getElementById("inputNama").value,
        kategori: document.getElementById("inputKategori").value,
        stok: parseInt(document.getElementById("inputStok").value),
        harga: parseFloat(document.getElementById("inputHarga").value),
        deskripsi: document.getElementById("inputDeskripsi").value
    };

    try {
        if (currentObatId) {
            // Update
            await fetch(`${API_URL}/obat/${currentObatId}`, {
                method: "PUT",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(payload)
            });
        } else {
            // Create
            await fetch(`${API_URL}/obat/`, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(payload)
            });
        }
        
        modal.classList.remove("active");
        fetchObat();
    } catch (error) {
        alert("Gagal menyimpan data!");
        console.error(error);
    }
};

// Delete Data
async function deleteObat(id) {
    if (confirm("Yakin ingin menghapus obat ini?")) {
        try {
            await fetch(`${API_URL}/obat/${id}`, { method: "DELETE" });
            fetchObat();
        } catch (error) {
            alert("Gagal menghapus data!");
            console.error(error);
        }
    }
}

// === CHATBOT AI LOGIC ===
const chatInput = document.getElementById("chatInput");
const btnSendChat = document.getElementById("btnSendChat");
const chatBox = document.getElementById("chatBox");

function appendMessage(text, sender) {
    const div = document.createElement("div");
    div.classList.add("message", sender === 'user' ? "user-message" : "ai-message");
    
    // Convert markdown bold to html bold for better reading
    let formattedText = text.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
    div.innerHTML = `<p>${formattedText}</p>`;
    
    chatBox.appendChild(div);
    chatBox.scrollTop = chatBox.scrollHeight;
}

function showTyping() {
    const div = document.createElement("div");
    div.classList.add("typing-indicator");
    div.id = "typingIndicator";
    div.innerHTML = `<span></span><span></span><span></span>`;
    chatBox.appendChild(div);
    chatBox.scrollTop = chatBox.scrollHeight;
}

function hideTyping() {
    const el = document.getElementById("typingIndicator");
    if(el) el.remove();
}

async function sendChat() {
    const text = chatInput.value.trim();
    if (!text) return;

    appendMessage(text, 'user');
    chatInput.value = "";
    showTyping();

    try {
        const response = await fetch(`${API_URL}/chat`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ question: text })
        });
        
        const data = await response.json();
        hideTyping();
        
        if(response.ok) {
            appendMessage(data.answer, 'ai');
        } else {
            appendMessage("Maaf, terjadi error internal: " + data.detail, 'ai');
        }
    } catch (error) {
        hideTyping();
        appendMessage("Maaf, koneksi ke server AI terputus.", 'ai');
        console.error(error);
    }
}

btnSendChat.onclick = sendChat;
chatInput.onkeypress = (e) => {
    if (e.key === 'Enter') sendChat();
};

// Initial Load
fetchObat();
