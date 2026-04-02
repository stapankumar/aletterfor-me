const API = "http://127.0.0.1:8000";
let selectedDays = 180;

// Delivery option buttons
document.querySelectorAll(".option-btn").forEach(btn => {
    btn.addEventListener("click", () => {
        document.querySelectorAll(".option-btn").forEach(b => b.classList.remove("active"));
        btn.classList.add("active");
        if (btn.dataset.days === "custom") {
            document.getElementById("custom-days").style.display = "block";
            selectedDays = null;
        } else {
            document.getElementById("custom-days").style.display = "none";
            selectedDays = parseInt(btn.dataset.days);
        }
    });
});

document.getElementById("custom-days").addEventListener("input", (e) => {
    selectedDays = parseInt(e.target.value);
});

async function sendLetter() {
    const content = document.getElementById("content").value.trim();
    const email = document.getElementById("email").value.trim();
    const is_public = document.getElementById("is-public").checked;
    const btn = document.getElementById("send-btn");
    const msg = document.getElementById("message");

    if (!content || content.length < 10) {
        msg.className = "message error";
        msg.textContent = "your letter is too short.";
        return;
    }
    if (!email) {
        msg.className = "message error";
        msg.textContent = "please enter your email.";
        return;
    }
    if (!selectedDays || selectedDays < 1) {
        msg.className = "message error";
        msg.textContent = "please choose when to receive it.";
        return;
    }

    btn.disabled = true;
    btn.textContent = "sealing...";
    msg.className = "message";
    msg.textContent = "";

    try {
        const res = await fetch(`${API}/letters`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ content, email, deliver_in_days: selectedDays, is_public })
        });

        const data = await res.json();

        if (res.ok) {
            msg.className = "message success";
            msg.textContent = `sealed 💌 you'll receive it on ${data.deliver_on}`;
            document.getElementById("content").value = "";
            document.getElementById("email").value = "";
        } else {
            msg.className = "message error";
            msg.textContent = data.detail || "something went wrong.";
        }
    } catch (e) {
        msg.className = "message error";
        msg.textContent = "could not reach the server.";
    }

    btn.disabled = false;
    btn.textContent = "seal & send 💌";
}

async function loadPublicLetters() {
    try {
        const res = await fetch(`${API}/letters/public`);
        const letters = await res.json();
        const container = document.getElementById("public-letters");

        if (letters.length === 0) {
            container.innerHTML = `<p style="text-align:center; color:#bbb; font-size:14px;">no public letters yet. be the first.</p>`;
            return;
        }

        container.innerHTML = letters.map(l => `
            <div class="letter-card">
                <p>${l.content}</p>
                <div class="date">written on ${l.created_at}</div>
            </div>
        `).join("");
    } catch (e) {
        console.log("Could not load public letters");
    }
}

loadPublicLetters();