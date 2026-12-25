import { useState } from "react";
import "./App.css";

function getCookie(name) {
  const cookie = document.cookie
    .split("; ")
    .find((row) => row.startsWith(name + "="));

  return cookie ? decodeURIComponent(cookie.split("=")[1]) : "";
}

function App() {
  const [username, setUsername] = useState(
    sessionStorage.getItem("username") || ""
  );

  const [message, setMessage] = useState("");

  async function handleLogout() {
    try {
      const response = await fetch("/djangoapp/logout", {
        method: "POST",
        credentials: "same-origin",
        headers: {
          "X-CSRFToken": getCookie("csrftoken"),
        },
      });

      if (!response.ok) {
        throw new Error("Échec de la déconnexion");
      }

      sessionStorage.removeItem("username");
      setUsername("");
      setMessage("Déconnexion réussie.");

      alert("Logging out " + username + "...");

      window.location.href = "/";
    } catch (error) {
      console.error(error);
      setMessage("Impossible de se déconnecter.");
    }
  }

  return (
    <main className="app-container">
      <header>
        <h1>AutoAvis</h1>
        <p>Plateforme d'avis sur les concessionnaires automobiles</p>
      </header>

      <section>
        {username ? (
          <>
            <h2>Bienvenue, {username} !</h2>

            <button type="button" onClick={handleLogout}>
              Logout
            </button>
          </>
        ) : (
          <>
            <h2>Bienvenue sur AutoAvis</h2>
            <p>Connectez-vous pour partager votre expérience.</p>

            <a href="/login/">Se connecter</a>
            <br />
            <a href="/register/">Créer un compte</a>
          </>
        )}

        {message && <p role="status">{message}</p>}
      </section>
    </main>
  );
}

export default App;
