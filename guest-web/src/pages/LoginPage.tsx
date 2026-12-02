import type { FormEvent } from "react";
import "./style/LoginPage.css";

export function LoginPage() {
  // Dummy login: no credential check yet, it only opens the dashboard.
  const handleSubmit = (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    window.location.hash = "dashboard";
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

            <button type="submit" className="btn-primary">
              Log in
            </button>
          </form>

          <p className="login-footer">
            Don&apos;t have an account? <a href="#register">Create account</a>
          </p>
        </section>
      </main>
    </div>
  );
}
