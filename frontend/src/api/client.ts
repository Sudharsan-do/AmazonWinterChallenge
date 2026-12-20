import { getAuthHeaders } from "../auth/cognitoAuth";
import type {
  AgentChatResponse,
  AgentStreamEvent,
  AuthConfig,
  CreateWeddingRequest,
  CsvImportResponse,
  Guest,
  GuestPassRecord,
  GuestQrPreview,
  InvitationSendResponse,
  ManualMoveResult,
  Opening,
  PublicRsvpInfoResponse,
  QrVerifyResponse,
  RsvpStatus,
  SolverWeights,
  StateDeltaEvent,
  StateHistorySummary,
  TableConfig,
  VenueConfig,
  WeddingState,
} from "../types/wedding";

const API_BASE = (import.meta.env.VITE_API_BASE_URL ?? "").replace(/\/$/, "");

async function apiFetch<T>(url: string, init?: RequestInit): Promise<T> {
  const res = await fetch(`${API_BASE}${url}`, {
    ...init,
    headers: {
      ...(init?.body instanceof FormData ? {} : { "Content-Type": "application/json" }),
      ...getAuthHeaders(),
      ...(init?.headers ?? {}),
    },
  });
  if (!res.ok) {
    let detail = `Request failed (${res.status})`;
    try {
      const data = await res.json();
      if (data?.detail) {
        detail = typeof data.detail === "string" ? data.detail : JSON.stringify(data.detail);
      }
    } catch {
      // ignore non-json body
    }
    throw new Error(detail);
  }
  return (await res.json()) as T;
}

export const api = {
  getState: () => apiFetch<WeddingState>("/api/state"),

  createWedding: (payload: CreateWeddingRequest) =>
    apiFetch<WeddingState>("/api/wedding/create", {
      method: "POST",
      body: JSON.stringify(payload),
    }),

  updateMetadata: (payload: { wedding_name: string; couple_names: string; event_date: string }) =>
    apiFetch<WeddingState>("/api/wedding/metadata", {
      method: "PATCH",
      body: JSON.stringify(payload),
    }),

  updateVenue: (venue: VenueConfig) =>
    apiFetch<WeddingState>("/api/venue", {
      method: "PUT",
      body: JSON.stringify(venue),
    }),

  addTable: (table: TableConfig) =>
    apiFetch<WeddingState>("/api/venue/tables", {
      method: "POST",
      body: JSON.stringify(table),
    }),

  updateTable: (tableId: string, table: TableConfig) =>
    apiFetch<WeddingState>(`/api/venue/tables/${encodeURIComponent(tableId)}`, {
      method: "PATCH",
      body: JSON.stringify(table),
    }),

  deleteTable: (tableId: string) =>
    apiFetch<WeddingState>(`/api/venue/tables/${encodeURIComponent(tableId)}`, {
      method: "DELETE",
    }),

  addOpening: (opening: Opening) =>
    apiFetch<WeddingState>("/api/venue/openings", {
      method: "POST",
      body: JSON.stringify(opening),
    }),

  deleteOpening: (openingId: string) =>
    apiFetch<WeddingState>(`/api/venue/openings/${encodeURIComponent(openingId)}`, {
      method: "DELETE",
    }),

  createGuest: (guest: Guest) =>
    apiFetch<WeddingState>("/api/guests", {
      method: "POST",
      body: JSON.stringify(guest),
    }),

  updateGuest: (guestId: string, guest: Guest) =>
    apiFetch<WeddingState>(`/api/guests/${encodeURIComponent(guestId)}`, {
      method: "PUT",
      body: JSON.stringify(guest),
    }),

  deleteGuest: (guestId: string) =>
    apiFetch<WeddingState>(`/api/guests/${encodeURIComponent(guestId)}`, {
      method: "DELETE",
    }),

  importGuests: (file: File, mode: "replace" | "merge") => {
    const fd = new FormData();
    fd.append("file", file);
    fd.append("mode", mode);
    return apiFetch<CsvImportResponse>("/api/guests/import", {
      method: "POST",
      body: fd,
    });
  },

  solve: (opts: { weights?: SolverWeights; preserve_existing: boolean; as_proposal: boolean }) =>
    apiFetch<WeddingState>("/api/solve", {
      method: "POST",
      body: JSON.stringify(opts),
    }),

  handleLateRsvp: (payload: {
    new_guests: Guest[];
    status_updates: Record<string, RsvpStatus>;
    weights?: SolverWeights;
  }) =>
    apiFetch<WeddingState>("/api/rsvp/late", {
      method: "POST",
      body: JSON.stringify(payload),
    }),

  approveProposal: () =>
    apiFetch<WeddingState>("/api/proposal/approve", {
      method: "POST",
    }),

  discardProposal: () =>
    apiFetch<WeddingState>("/api/proposal/discard", {
      method: "POST",
    }),

  manualMove: (payload: {
    guest_id: string;
    target_table_id: string;
    swap_with_guest_id?: string | null;
    apply_to: "approved" | "draft";
  }) =>
    apiFetch<ManualMoveResult>("/api/plan/manual-move", {
      method: "POST",
      body: JSON.stringify(payload),
    }),

  getAuthConfig: () => apiFetch<AuthConfig>("/api/auth/config"),

  getAuthMe: () =>
    apiFetch<{
      user: { sub: string; email?: string | null; auth_mode: string };
      has_wedding: boolean;
      email_test_mode: boolean;
      test_recipient_email?: string | null;
    }>("/api/auth/me"),

  clearUserData: () =>
    apiFetch<{ cleared: boolean; owner_sub: string; deleted_items: number }>(
      "/api/user/clear-data",
      {
        method: "POST",
      }
    ),

  getStateHistory: (limit = 40) =>
    apiFetch<StateHistorySummary[]>(`/api/state/history?limit=${limit}`),

  getStateEvent: (version: number) =>
    apiFetch<StateDeltaEvent>(`/api/state/events/${version}`),

  rollbackState: (targetVersion: number, reason: string) =>
    apiFetch<WeddingState>("/api/state/rollback", {
      method: "POST",
      body: JSON.stringify({ target_version: targetVersion, reason }),
    }),

  listPasses: () => apiFetch<GuestPassRecord[]>("/api/passes"),

  getGuestQrPass: (guestId: string, rotate = false) =>
    apiFetch<GuestQrPreview>(
      `/api/passes/${encodeURIComponent(guestId)}/qr?rotate=${rotate ? "true" : "false"}`
    ),

  verifyQrPass: (token: string, markCheckedIn = true) =>
    apiFetch<QrVerifyResponse>("/api/passes/verify", {
      method: "POST",
      body: JSON.stringify({ token, mark_checked_in: markCheckedIn }),
    }),

  sendInvitations: (payload: {
    scope: "all" | "all_confirmed" | "unsent_only" | "group" | "specific";
    group_name?: string;
    guest_ids?: string[];
  }) =>
    apiFetch<InvitationSendResponse>("/api/invitations/send", {
      method: "POST",
      body: JSON.stringify(payload),
    }),

  getPublicRsvpInfo: (token: string) =>
    apiFetch<PublicRsvpInfoResponse>(
      `/api/rsvp/public?token=${encodeURIComponent(token)}`
    ),

  respondPublicRsvp: (token: string, response: "confirmed" | "declined") =>
    apiFetch<PublicRsvpInfoResponse>("/api/rsvp/public/respond", {
      method: "POST",
      body: JSON.stringify({ token, response }),
    }),

  agentChat: (message: string, history: Array<{ role: string; content: string }> = []) =>
    apiFetch<AgentChatResponse>("/api/agent/chat", {
      method: "POST",
      body: JSON.stringify({ message, history }),
    }),

  agentChatStream: async (
    message: string,
    history: Array<{ role: string; content: string }>,
    onEvent: (ev: AgentStreamEvent) => void,
    signal?: AbortSignal
  ): Promise<void> => {
    const res = await fetch(`${API_BASE}/api/agent/chat/stream`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        ...getAuthHeaders(),
      },
      body: JSON.stringify({ message, history }),
      signal,
    });
    if (!res.ok || !res.body) {
      let detail = `Agent stream failed (${res.status})`;
      try {
        const data = await res.json();
        if (data?.detail) detail = String(data.detail);
      } catch {
        // ignore non-json error body
      }
      throw new Error(detail);
    }

    const reader = res.body.getReader();
    const decoder = new TextDecoder();
    let buffer = "";

    while (true) {
      const { value, done } = await reader.read();
      if (done) break;
      buffer += decoder.decode(value, { stream: true });
      const parts = buffer.split("\n\n");
      buffer = parts.pop() ?? "";
      for (const part of parts) {
        for (const line of part.split("\n")) {
          if (!line.startsWith("data: ")) continue;
          const raw = line.slice(6).trim();
          if (!raw) continue;
          try {
            onEvent(JSON.parse(raw) as AgentStreamEvent);
          } catch {
            // ignore malformed event chunk
          }
        }
      }
    }
    // Flush trailing buffered event if stream closed without double newline
    for (const line of buffer.split("\n")) {
      if (!line.startsWith("data: ")) continue;
      const raw = line.slice(6).trim();
      if (!raw) continue;
      try {
        onEvent(JSON.parse(raw) as AgentStreamEvent);
      } catch {
        // ignore
      }
    }
  },
};
