/** The account returned by POST /api/auth/login. No password is ever stored here. */
export interface AuthUser {
  id: number;
  email: string;
  user_role: string;
}

const STORAGE_KEY = "miamar-user";

export function saveCurrentUser(user: AuthUser): void {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(user));
}

export function getCurrentUser(): AuthUser | null {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    return raw ? (JSON.parse(raw) as AuthUser) : null;
  } catch {
    return null;
  }
}

export function clearCurrentUser(): void {
  localStorage.removeItem(STORAGE_KEY);
}
