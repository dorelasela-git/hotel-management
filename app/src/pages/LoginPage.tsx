import { useState } from "react";
import type { FormEvent } from "react";
import { apiClient } from "../api/client";
import { saveCurrentUser } from "../auth/session";
import type { AuthUser } from "../auth/session";
import "./style/LoginPage.css";

export function LoginPage() {
  const [error, setError] = useState<string | null>(null);
  const [submitting, setSubmitting] = useState(false);

  const handleSubmit = async (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    const form = event.currentTarget;
    const formData = new FormData(form);
    const email = String(formData.get("email") ?? "").trim();
    const password = String(formData.get("password") ?? "");

    setError(null);
    setSubmitting(true);
    try {
      const user = await apiClient.post<AuthUser>("/auth/login", { email, password });
      saveCurrentUser(user);
      window.location.hash = "dashboard";
    } catch (err) {
      setError(
        err instanceof Error && err.message.includes("401")
          ? "Invalid email or password."
          : "Could not reach the server. Please try again.",
      );
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <div className="login-page">
      <header className="login-header">
        <span className="login-brand">MiaMar Hotel</span>
      </header>

      <main className="login-main">
        <section className="login-card" aria-labelledby="login-title">
          <h1 id="login-title" className="login-title">
            Log in
          </h1>
          <p className="login-subtitle">Sign in to manage your reservations.</p>

          <form className="login-form" onSubmit={handleSubmit} noValidate>
            <div className="form-field">
              <label htmlFor="login-email">Email</label>
              <input
                id="login-email"
                name="email"
                type="email"
                autoComplete="email"
                placeholder="you@example.com"
                required
              />
            </div>

            <div className="form-field">
              <label htmlFor="login-password">Password</label>
              <input
                id="login-password"
                name="password"
                type="password"
                autoComplete="current-password"
                placeholder="Enter your password"
                required
              />
            </div>

            <button type="submit" className="btn-primary" disabled={submitting}>
              {submitting ? "Logging in..." : "Log in"}
            </button>

            {error && (
              <p className="form-notice" role="alert">
                {error}
              </p>
            )}
          </form>

          <p className="login-footer">
            Don&apos;t have an account? <a href="#register">Create account</a>
          </p>
        </section>
      </main>
    </div>
  );
}
