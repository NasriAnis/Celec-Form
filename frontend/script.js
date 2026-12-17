const form = document.getElementById("form");
const msg = document.getElementById("msg");

form.addEventListener("submit", async (e) => {
  e.preventDefault();
  const fd = new FormData(form);
  const domains = fd.getAll("domains");

  if (!domains.length) {
    msg.className = "err";
    msg.textContent = "Choisis au moins un domaine.";
    return;
  }

  const data = Object.fromEntries(fd);
  data.domains = domains;

  const btn = form.querySelector("button");
  btn.disabled = true;
  try {
    const res = await fetch("/api/participants", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(data),
    });
    if (!res.ok) throw new Error();
    form.reset();
    msg.className = "ok";
    msg.textContent = "Merci ! Ton inscription a été enregistrée.";
  } catch {
    msg.className = "err";
    msg.textContent = "Erreur, réessaie.";
  } finally {
    btn.disabled = false;
  }
});
