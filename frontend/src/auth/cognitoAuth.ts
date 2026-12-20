import type { AuthConfig } from "../types/wedding";

const TOKEN_STORAGE_KEY = "shaadi_auth_session_v1";
const PKCE_VERIFIER_KEY = "shaadi_pkce_verifier";

export interface AuthSession {
  mode: "cognito" | "local";
  email: string;
  idToken?: string;
  expiresAt?: number;
}

function base64UrlEncode(bytes: Uint8Array): string {
  let bin = "";
  bytes.forEach((b) => {
    bin += String.fromCharCode(b);
  });
  return btoa(bin).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
}

async function createPkcePair(): Promise<{ verifier: string; challenge: string }> {
  const randomBytes = new Uint8Array(32);
  crypto.getRandomValues(randomBytes);
  const verifier = base64UrlEncode(randomBytes);
  const digest = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(verifier));
  const challenge = base64UrlEncode(new Uint8Array(digest));
  return { verifier, challenge };
}

export function getStoredSession(): AuthSession | null {
  try {
    const raw = sessionStorage.getItem(TOKEN_STORAGE_KEY);
    if (!raw) return null;
    const parsed = JSON.parse(raw) as AuthSession;
    if (parsed.mode === "cognito") {
      if (!parsed.idToken) {
        sessionStorage.removeItem(TOKEN_STORAGE_KEY);
        return null;
      }
    } else if (parsed.mode !== "local") {
      sessionStorage.removeItem(TOKEN_STORAGE_KEY);
      return null;
    }
    if (parsed.expiresAt && Date.now() > parsed.expiresAt) {
      sessionStorage.removeItem(TOKEN_STORAGE_KEY);
      return null;
    }
    return parsed;
  } catch {
    return null;
  }
}

export function saveSession(session: AuthSession): void {
  sessionStorage.setItem(TOKEN_STORAGE_KEY, JSON.stringify(session));
}

export function clearSession(): void {
  sessionStorage.removeItem(TOKEN_STORAGE_KEY);
  sessionStorage.removeItem(PKCE_VERIFIER_KEY);
}

export function startCognitoLogout(cfg: AuthConfig | null): boolean {
  clearSession();
  if (cfg?.cognito_enabled && cfg.cognito_domain && cfg.app_client_id) {
    const logoutUri = `${window.location.origin}/`;
    const params = new URLSearchParams({
      client_id: cfg.app_client_id,
      logout_uri: logoutUri,
    });
    window.location.assign(`https://${cfg.cognito_domain}/logout?${params.toString()}`);
    return true;
  }
  return false;
}

export function getAuthHeaders(): Record<string, string> {
  const sess = getStoredSession();
  if (sess?.mode === "cognito" && sess.idToken) {
    return { Authorization: `Bearer ${sess.idToken}` };
  }
  if (sess?.mode === "local" && sess.email) {
    return { "X-Local-User": sess.email };
  }
  return {};
}

export async function startCognitoLogin(cfg: AuthConfig): Promise<void> {
  if (!cfg.cognito_domain || !cfg.app_client_id) {
    throw new Error("Cognito Hosted UI domain or app client ID is not configured.");
  }
  const { verifier, challenge } = await createPkcePair();
  sessionStorage.setItem(PKCE_VERIFIER_KEY, verifier);
  const redirectUri = `${window.location.origin}/`;
  const params = new URLSearchParams({
    response_type: "code",
    client_id: cfg.app_client_id,
    redirect_uri: redirectUri,
    scope: "openid email profile",
    code_challenge_method: "S256",
    code_challenge: challenge,
  });
  window.location.assign(`https://${cfg.cognito_domain}/oauth2/authorize?${params.toString()}`);
}

export async function completeCognitoCallbackIfPresent(cfg: AuthConfig): Promise<AuthSession | null> {
  const url = new URL(window.location.href);
  const code = url.searchParams.get("code");
  if (!code || !cfg.cognito_domain || !cfg.app_client_id) {
    return null;
  }
  const verifier = sessionStorage.getItem(PKCE_VERIFIER_KEY);
  if (!verifier) return null;

  const redirectUri = `${window.location.origin}/`;
  const body = new URLSearchParams({
    grant_type: "authorization_code",
    client_id: cfg.app_client_id,
    code,
    redirect_uri: redirectUri,
    code_verifier: verifier,
  });

  const res = await fetch(`https://${cfg.cognito_domain}/oauth2/token`, {
    method: "POST",
    headers: { "Content-Type": "application/x-www-form-urlencoded" },
    body: body.toString(),
  });
  if (!res.ok) {
    throw new Error("Failed to exchange Cognito authorization code.");
  }
  const tokens = (await res.json()) as {
    id_token: string;
    expires_in?: number;
  };
  sessionStorage.removeItem(PKCE_VERIFIER_KEY);
  url.searchParams.delete("code");
  url.searchParams.delete("state");
  window.history.replaceState({}, "", url.toString());

  let email = "organizer@shaadi-solver";
  try {
    const payload = JSON.parse(atob(tokens.id_token.split(".")[1]));
    if (payload?.email) email = String(payload.email);
  } catch {
    // ignore decode error
  }
  const session: AuthSession = {
    mode: "cognito",
    email,
    idToken: tokens.id_token,
    expiresAt: Date.now() + (tokens.expires_in ?? 3600) * 1000,
  };
  saveSession(session);
  return session;
}
