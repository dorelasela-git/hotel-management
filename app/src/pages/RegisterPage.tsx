import { useState } from "react";
import type { FormEvent } from "react";
import { apiClient } from "../api/client";
import "./style/LoginPage.css";

const MIN_PASSWORD_LENGTH = 8;
const EMAIL_PATTERN = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

interface RegisterErrors {
  email?: string;
  password?: string;
  confirmPassword?: string;
}

export function RegisterPage() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [confirmPassword, setConfirmPassword] = useState("");
  const [errors, setErrors] = useState<RegisterErrors>({});
  const [notice, setNotice] = useState<string | null>(null);
  const [submitting, setSubmitting] = useState(false);

  const validate = (): RegisterErrors => {
    const result: RegisterErrors = {};
    if (!EMAIL_PATTERN.test(email.trim())) {
      result.email = "Enter a valid email address.";
    }
    if (password.length < MIN_PASSWORD_LENGTH) {
      result.password = `Password must be at least ${MIN_PASSWORD_LENGTH} characters.`;
    }
    if (confirmPassword !== password) {
      result.confirmPassword = "Passwords do not match.";
    }
    return result;
  };

  const handleSubmit = async (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    const result = validate();
    setErrors(result);
    setNotice(null);
    if (Object.keys(result).length > 0) {
      return;
    }

    setSubmitting(true);
    try {
      await apiClient.post("/auth/register", {
        email: email.trim(),
        password,
      });
      window.location.hash = "login";
    } catch (err) {
      const message = err instanceof Error ? err.message : "";
      if (message.includes("409")) {
        setErrors({ email: "An account with this email already exists." });
      } else if (message.includes("400")) {
        setNotice("Please check the details and try again.");
      } else {
        setNotice("Could not reach the server. Please try again.");
      }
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
        <section className="login-card" aria-labelledby="register-title">
          <h1 id="register-title" className="login-title">
            Create account
          </h1>
          <p className="login-subtitle">
            Register to book rooms and manage your reservations.
          </p>

          <form className="login-form" onSubmit={handleSubmit} noValidate>
            <div className="form-field">
              <label htmlFor="register-email">Email</label>
              <input
                id="register-email"
                name="email"
                type="email"
                autoComplete="email"
                placeholder="you@example.com"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                aria-invalid={errors.email ? true : undefined}
                aria-describedby={
                  errors.email ? "register-email-error" : undefined
                }
                required
              />
              {errors.email && (
                <span
                  id="register-email-error"
                  className="field-error"
                  role="alert"
                >
                  {errors.email}
                </span>
              )}
            </div>

            <div className="form-field">
              <label htmlFor="register-password">Password</label>
              <input
                id="register-password"
                name="password"
                type="password"
                autoComplete="new-password"
                placeholder={`At least ${MIN_PASSWORD_LENGTH} characters`}
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                aria-invalid={errors.password ? true : undefined}
                aria-describedby={
                  errors.password ? "register-password-error" : undefined
                }
                required
              />
              {errors.password && (
                <span
                  id="register-password-error"
                  className="field-error"
                  role="alert"
                >
                  {errors.password}
                </span>
              )}
            </div>

            <div className="form-field">
              <label htmlFor="register-confirm-password">
                Confirm password
              </label>
              <input
                id="register-confirm-password"
                name="confirmPassword"
                type="password"
                autoComplete="new-password"
                placeholder="Repeat your password"
                value={confirmPassword}
                onChange={(e) => setConfirmPassword(e.target.value)}
                aria-invalid={errors.confirmPassword ? true : undefined}
                aria-describedby={
                  errors.confirmPassword ? "register-confirm-error" : undefined
                }
                required
              />
              {errors.confirmPassword && (
                <span
                  id="register-confirm-error"
                  className="field-error"
                  role="alert"
                >
                  {errors.confirmPassword}
                </span>
              )}
            </div>

            <button type="submit" className="btn-primary" disabled={submitting}>
              {submitting ? "Creating account..." : "Create account"}
            </button>

            {notice && (
              <p className="form-notice" role="status">
                {notice}
              </p>
            )}
          </form>

          <p className="login-footer">
            Already have an account? <a href="#login">Log in</a>
          </p>
        </section>
      </main>
    </div>
  );
}
