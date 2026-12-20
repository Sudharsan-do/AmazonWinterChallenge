import React, { useEffect, useMemo, useState } from "react";
import {
  Check,
  CheckCircle2,
  Mail,
  Search,
  Send,
  UserCheck,
  Users,
  X,
} from "lucide-react";
import { api } from "../../api/client";
import type {
  Guest,
  GuestPassRecord,
  InvitationSendResponse,
} from "../../types/wedding";

type InviteScopeTab = "all" | "group" | "specific" | "unsent_only";

interface SendInvitationsModalProps {
  guests: Guest[];
  emailTestMode?: boolean;
  onClose: () => void;
  onSentComplete: (res: InvitationSendResponse) => Promise<void> | void;
}

export const SendInvitationsModal: React.FC<SendInvitationsModalProps> = ({
  guests,
  emailTestMode = false,
  onClose,
  onSentComplete,
}) => {
  const [scope, setScope] = useState<InviteScopeTab>("group");
  const [selectedGroup, setSelectedGroup] = useState<string>("");
  const [groupFilter, setGroupFilter] = useState<string>("");
  const [specificSearch, setSpecificSearch] = useState<string>("");
  const [selectedGuestIds, setSelectedGuestIds] = useState<string[]>([]);
  const [passesByGuest, setPassesByGuest] = useState<Record<string, GuestPassRecord>>({});

  const [isSending, setIsSending] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [lastResult, setLastResult] = useState<InvitationSendResponse | null>(null);

  const loadPasses = async () => {
    try {
      const list = await api.listPasses();
      const map: Record<string, GuestPassRecord> = {};
      list.forEach((p) => {
        map[p.guest_id] = p;
      });
      setPassesByGuest(map);
    } catch {
      // non-fatal preview metadata
    }
  };

  useEffect(() => {
    void loadPasses();
  }, []);

  const groupSummaries = useMemo(() => {
    const counts = new Map<
      string,
      { name: string; total: number; gmailCount: number; confirmed: number; pending: number }
    >();
    guests.forEach((g) => {
      const grp = (g.group || "").trim();
      if (!grp) return;
      const cur = counts.get(grp) ?? {
        name: grp,
        total: 0,
        gmailCount: 0,
        confirmed: 0,
        pending: 0,
      };
      cur.total += 1;
      if ((g.email || "").trim().toLowerCase().endsWith("@gmail.com")) {
        cur.gmailCount += 1;
      }
      if (g.rsvp_status === "confirmed") cur.confirmed += 1;
      if (g.rsvp_status === "pending") cur.pending += 1;
      counts.set(grp, cur);
    });
    return Array.from(counts.values()).sort((a, b) => a.name.localeCompare(b.name));
  }, [guests]);

  useEffect(() => {
    if (!selectedGroup && groupSummaries.length > 0) {
      setSelectedGroup(groupSummaries[0].name);
    }
  }, [groupSummaries, selectedGroup]);

  const filteredGroups = useMemo(() => {
    const q = groupFilter.trim().toLowerCase();
    if (!q) return groupSummaries;
    return groupSummaries.filter((g) => g.name.toLowerCase().includes(q));
  }, [groupSummaries, groupFilter]);

  const guestsInSelectedGroup = useMemo(() => {
    if (!selectedGroup) return [];
    return guests.filter((g) => (g.group || "").trim() === selectedGroup);
  }, [guests, selectedGroup]);

  const filteredSpecificGuests = useMemo(() => {
    const q = specificSearch.trim().toLowerCase();
    if (!q) return guests;
    return guests.filter(
      (g) =>
        g.name.toLowerCase().includes(q) ||
        (g.email || "").toLowerCase().includes(q) ||
        (g.group || "").toLowerCase().includes(q) ||
        g.guest_id.toLowerCase().includes(q)
    );
  }, [guests, specificSearch]);

  const unsentGuests = useMemo(() => {
    return guests.filter((g) => {
      const p = passesByGuest[g.guest_id];
      return !p || p.invite_status === "not_sent" || p.invite_status === "revoked" || p.invite_status === "bounced";
    });
  }, [guests, passesByGuest]);

  const gmailGuestCount = useMemo(
    () =>
      guests.filter((g) => (g.email || "").trim().toLowerCase().endsWith("@gmail.com")).length,
    [guests]
  );

  const selectedSet = useMemo(() => new Set(selectedGuestIds), [selectedGuestIds]);

  const toggleGuest = (guestId: string) => {
    setSelectedGuestIds((prev) =>
      prev.includes(guestId) ? prev.filter((id) => id !== guestId) : [...prev, guestId]
    );
  };

  const handleSelectAllVisible = () => {
    const next = new Set(selectedGuestIds);
    filteredSpecificGuests.forEach((g) => next.add(g.guest_id));
    setSelectedGuestIds(Array.from(next));
  };

  const handleClearSpecific = () => {
    setSelectedGuestIds([]);
  };

  const targetCount = useMemo(() => {
    if (scope === "all") return guests.length;
    if (scope === "group") return guestsInSelectedGroup.length;
    if (scope === "specific") return selectedGuestIds.length;
    return unsentGuests.length;
  }, [scope, guests.length, guestsInSelectedGroup.length, selectedGuestIds.length, unsentGuests.length]);

  const canSend =
    !isSending &&
    ((scope === "all" && guests.length > 0) ||
      (scope === "group" && Boolean(selectedGroup) && guestsInSelectedGroup.length > 0) ||
      (scope === "specific" && selectedGuestIds.length > 0) ||
      (scope === "unsent_only" && unsentGuests.length > 0));

  const handleSend = async () => {
    if (!canSend) return;
    setIsSending(true);
    setError(null);
    setLastResult(null);
    try {
      const payload =
        scope === "group"
          ? { scope: "group" as const, group_name: selectedGroup }
          : scope === "specific"
            ? { scope: "specific" as const, guest_ids: selectedGuestIds }
            : { scope };
      const res = await api.sendInvitations(payload);
      setLastResult(res);
      await loadPasses();
      await onSentComplete(res);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to send invitations.");
    } finally {
      setIsSending(false);
    }
  };

  return (
    <div className="fixed inset-0 z-50 bg-black/55 backdrop-blur-sm flex items-center justify-center p-4">
      <div className="w-full max-w-2xl rounded-2xl border border-[#C9A96E] bg-[#FAF5EB] text-[#2D1E17] shadow-2xl overflow-hidden flex flex-col max-h-[88vh]">
        {/* Header */}
        <div className="bg-[#3D0F1C] px-5 py-3.5 text-amber-50 flex items-center justify-between border-b border-amber-400/30">
          <div className="flex items-center gap-2.5">
            <Mail className="w-5 h-5 text-amber-300" />
            <div>
              <h2 className="font-display text-lg font-bold text-amber-100">
                Send Wedding Invitations
              </h2>
              <p className="text-[11px] text-amber-200/80">
                Choose a family/group, specific guests, unsent guests, or all guests. Each email includes Accept / Decline RSVP links &amp; an entry QR pass.
              </p>
            </div>
          </div>
          <button
            type="button"
            onClick={onClose}
            className="p-1.5 rounded-lg hover:bg-white/10 text-amber-200"
            aria-label="Close invitations dialog"
          >
            <X className="w-4 h-4" />
          </button>
        </div>

        {/* Scope Tabs */}
        <div className="px-5 pt-3 pb-2 bg-[#FFFDF8] border-b border-[#E5D4B3] flex flex-wrap gap-1.5">
          {(
            [
              { id: "group", label: "By Family / Group", icon: Users },
              { id: "specific", label: `Specific People (${selectedGuestIds.length})`, icon: UserCheck },
              { id: "all", label: `All Guests (${guests.length})`, icon: Mail },
              { id: "unsent_only", label: `Unsent Only (${unsentGuests.length})`, icon: Send },
            ] as const
          ).map((tab) => {
            const Icon = tab.icon;
            const active = scope === tab.id;
            return (
              <button
                key={tab.id}
                type="button"
                onClick={() => {
                  setScope(tab.id);
                  setError(null);
                  setLastResult(null);
                }}
                className={`inline-flex items-center gap-1.5 rounded-full px-3 py-1.5 text-xs font-semibold transition ${
                  active
                    ? "bg-[#4A1221] text-amber-100 shadow-sm"
                    : "bg-[#FAF5EB] text-[#4A1221] border border-[#C9A96E]/50 hover:bg-amber-50"
                }`}
              >
                <Icon className="w-3.5 h-3.5" />
                {tab.label}
              </button>
            );
          })}
        </div>

        {/* Tab Body */}
        <div className="p-5 overflow-y-auto flex-1 space-y-4 text-xs">
          {emailTestMode && (
            <div className="rounded-xl border border-amber-300 bg-amber-50/90 px-3.5 py-2.5 text-[11px] text-amber-950">
              <strong>Test Mode Active (EMAIL_TEST_MODE=true):</strong> DB tokens are generated for every targeted guest, while email delivery only goes to real <code>@gmail.com</code> addresses ({gmailGuestCount} in this guest list) and skips synthetic <code>.example</code> addresses.
            </div>
          )}

          {scope === "group" && (
            <div className="space-y-3">
              <div className="flex flex-col sm:flex-row sm:items-center gap-2 justify-between">
                <label className="text-[11px] font-semibold uppercase tracking-wide text-stone-600">
                  Select Family / Group ({groupSummaries.length} available)
                </label>
                <div className="relative w-full sm:w-56">
                  <Search className="w-3.5 h-3.5 text-stone-400 absolute left-2.5 top-2" />
                  <input
                    type="text"
                    value={groupFilter}
                    onChange={(e) => setGroupFilter(e.target.value)}
                    placeholder="Filter families/groups..."
                    className="w-full rounded-lg border border-stone-300 bg-white pl-8 pr-3 py-1.5 text-xs"
                  />
                </div>
              </div>

              {filteredGroups.length === 0 ? (
                <div className="rounded-xl border border-stone-200 bg-white p-4 text-center text-stone-500">
                  No matching family or group found in the guest list.
                </div>
              ) : (
                <div className="grid grid-cols-1 sm:grid-cols-2 gap-2 max-h-44 overflow-y-auto pr-1">
                  {filteredGroups.map((grp) => {
                    const active = selectedGroup === grp.name;
                    return (
                      <button
                        key={grp.name}
                        type="button"
                        onClick={() => setSelectedGroup(grp.name)}
                        className={`rounded-xl border px-3 py-2 text-left transition ${
                          active
                            ? "border-[#4A1221] bg-[#4A1221]/8 ring-1 ring-[#4A1221]"
                            : "border-stone-200 bg-white hover:border-[#C9A96E]"
                        }`}
                      >
                        <div className="font-semibold text-[#3D0F1C] flex items-center justify-between gap-2">
                          <span className="truncate">{grp.name}</span>
                          {active && <CheckCircle2 className="w-3.5 h-3.5 text-[#4A1221] shrink-0" />}
                        </div>
                        <div className="text-[11px] text-stone-600 mt-0.5">
                          {grp.total} guest{grp.total === 1 ? "" : "s"} · {grp.confirmed} confirmed · {grp.pending} pending
                          {grp.gmailCount > 0 ? ` · ${grp.gmailCount} Gmail` : ""}
                        </div>
                      </button>
                    );
                  })}
                </div>
              )}

              {selectedGroup && guestsInSelectedGroup.length > 0 && (
                <div className="rounded-xl border border-[#E5D4B3] bg-white p-3 space-y-1.5">
                  <div className="text-[11px] font-semibold text-stone-700">
                    Members in <span className="text-[#4A1221]">{selectedGroup}</span> ({guestsInSelectedGroup.length})
                  </div>
                  <div className="max-h-36 overflow-y-auto divide-y divide-stone-100">
                    {guestsInSelectedGroup.map((g) => {
                      const pass = passesByGuest[g.guest_id];
                      return (
                        <div key={g.guest_id} className="py-1.5 flex items-center justify-between gap-2">
                          <div className="min-w-0">
                            <span className="font-medium text-stone-800">{g.name}</span>{" "}
                            <span className="text-stone-500 text-[11px]">
                              {g.email || "No email"}
                            </span>
                          </div>
                          <div className="flex items-center gap-1.5 shrink-0">
                            <span className="rounded-full px-2 py-0.5 text-[10px] font-semibold bg-stone-100 text-stone-700">
                              {g.rsvp_status}
                            </span>
                            <span className="rounded-full px-2 py-0.5 text-[10px] font-semibold bg-amber-50 text-amber-800 border border-amber-200">
                              {pass?.invite_status ?? "not_sent"}
                            </span>
                          </div>
                        </div>
                      );
                    })}
                  </div>
                </div>
              )}
            </div>
          )}

          {scope === "specific" && (
            <div className="space-y-3">
              <div className="flex flex-wrap items-center gap-2">
                <div className="relative flex-1 min-w-[200px]">
                  <Search className="w-3.5 h-3.5 text-stone-400 absolute left-2.5 top-2" />
                  <input
                    type="text"
                    value={specificSearch}
                    onChange={(e) => setSpecificSearch(e.target.value)}
                    placeholder="Search by name, email, family, or guest ID..."
                    className="w-full rounded-lg border border-stone-300 bg-white pl-8 pr-3 py-1.5 text-xs"
                  />
                </div>
                <button
                  type="button"
                  onClick={handleSelectAllVisible}
                  className="rounded-lg border border-stone-300 bg-white hover:bg-stone-50 px-2.5 py-1.5 text-[11px] font-semibold text-stone-700"
                >
                  Select visible ({filteredSpecificGuests.length})
                </button>
                <button
                  type="button"
                  onClick={handleClearSpecific}
                  disabled={selectedGuestIds.length === 0}
                  className="rounded-lg border border-stone-300 bg-white hover:bg-stone-50 px-2.5 py-1.5 text-[11px] font-semibold text-stone-700 disabled:opacity-40"
                >
                  Clear ({selectedGuestIds.length})
                </button>
              </div>

              <div className="rounded-xl border border-stone-200 bg-white max-h-64 overflow-y-auto divide-y divide-stone-100">
                {filteredSpecificGuests.length === 0 ? (
                  <div className="p-4 text-center text-stone-500">
                    No guests match your search.
                  </div>
                ) : (
                  filteredSpecificGuests.map((g) => {
                    const checked = selectedSet.has(g.guest_id);
                    const pass = passesByGuest[g.guest_id];
                    return (
                      <label
                        key={g.guest_id}
                        className={`flex items-center justify-between gap-3 px-3 py-2 cursor-pointer hover:bg-amber-50/50 ${
                          checked ? "bg-amber-50/80" : ""
                        }`}
                      >
                        <div className="flex items-center gap-2.5 min-w-0">
                          <input
                            type="checkbox"
                            checked={checked}
                            onChange={() => toggleGuest(g.guest_id)}
                            className="rounded border-stone-300 text-[#4A1221] focus:ring-[#4A1221]"
                          />
                          <div className="min-w-0">
                            <div className="font-semibold text-stone-900 truncate">
                              {g.name}
                              {g.group && (
                                <span className="ml-1.5 font-normal text-stone-500">
                                  · {g.group}
                                </span>
                              )}
                            </div>
                            <div className="text-[11px] text-stone-500 truncate">
                              {g.email || "No email"} ({g.guest_id})
                            </div>
                          </div>
                        </div>
                        <div className="flex items-center gap-1.5 shrink-0">
                          <span
                            className={`rounded-full px-2 py-0.5 text-[10px] font-semibold ${
                              g.rsvp_status === "confirmed"
                                ? "bg-emerald-100 text-emerald-800"
                                : g.rsvp_status === "declined"
                                  ? "bg-rose-100 text-rose-800"
                                  : "bg-amber-100 text-amber-800"
                            }`}
                          >
                            {g.rsvp_status}
                          </span>
                          <span className="rounded-full px-2 py-0.5 text-[10px] font-semibold bg-stone-100 text-stone-700">
                            {pass?.invite_status ?? "not_sent"}
                          </span>
                        </div>
                      </label>
                    );
                  })
                )}
              </div>
            </div>
          )}

          {scope === "all" && (
            <div className="rounded-xl border border-[#E5D4B3] bg-white p-4 space-y-2">
              <div className="font-semibold text-sm text-[#3D0F1C]">
                Send Invitation to All {guests.length} Guests
              </div>
              <p className="text-stone-600 leading-relaxed">
                Generates/ensures a database RSVP token and embedded QR entry pass for all{" "}
                <strong>{guests.length}</strong> guests in this wedding, then sends each invitation email containing{" "}
                <strong>Yes, I Will Attend</strong> and <strong>Regretfully Decline</strong> actions.
              </p>
              <div className="grid grid-cols-3 gap-2 pt-1">
                <div className="rounded-lg bg-emerald-50 border border-emerald-200 p-2 text-center">
                  <div className="font-bold text-emerald-800 text-sm">
                    {guests.filter((g) => g.rsvp_status === "confirmed").length}
                  </div>
                  <div className="text-[10px] text-emerald-700">Confirmed</div>
                </div>
                <div className="rounded-lg bg-amber-50 border border-amber-200 p-2 text-center">
                  <div className="font-bold text-amber-800 text-sm">
                    {guests.filter((g) => g.rsvp_status === "pending").length}
                  </div>
                  <div className="text-[10px] text-amber-700">Pending</div>
                </div>
                <div className="rounded-lg bg-rose-50 border border-rose-200 p-2 text-center">
                  <div className="font-bold text-rose-800 text-sm">
                    {guests.filter((g) => g.rsvp_status === "declined").length}
                  </div>
                  <div className="text-[10px] text-rose-700">Declined</div>
                </div>
              </div>
            </div>
          )}

          {scope === "unsent_only" && (
            <div className="rounded-xl border border-[#E5D4B3] bg-white p-4 space-y-2">
              <div className="font-semibold text-sm text-[#3D0F1C]">
                Send to Unsent Guests ({unsentGuests.length})
              </div>
              <p className="text-stone-600 leading-relaxed">
                Only targets guests whose invitation status is currently <code>not_sent</code>, <code>revoked</code>, or <code>bounced</code> — ideal after adding new late-RSVP guests without re-emailing everyone else.
              </p>
            </div>
          )}

          {error && (
            <div className="rounded-xl border border-rose-200 bg-rose-50 px-3.5 py-2.5 text-rose-800">
              {error}
            </div>
          )}

          {lastResult && (
            <div className="rounded-xl border border-emerald-200 bg-emerald-50 px-3.5 py-2.5 text-emerald-900 space-y-1">
              <div className="font-semibold flex items-center gap-1.5">
                <Check className="w-4 h-4 text-emerald-700" />
                Processed via {lastResult.delivery_transport?.toUpperCase()}
              </div>
              <div>
                Sent: <strong>{lastResult.sent_count}</strong> · Queued:{" "}
                <strong>{lastResult.queued_count}</strong> · Skipped:{" "}
                <strong>{lastResult.skipped_count}</strong> · New DB Tokens:{" "}
                <strong>{lastResult.tokens_generated ?? 0}</strong>
              </div>
              {lastResult.notice && (
                <div className="text-[11px] text-emerald-800">{lastResult.notice}</div>
              )}
            </div>
          )}
        </div>

        {/* Footer */}
        <div className="px-5 py-3 bg-[#FFFDF8] border-t border-[#E5D4B3] flex items-center justify-between gap-3 text-xs">
          <div className="text-stone-600">
            Targeted: <strong>{targetCount}</strong> guest{targetCount === 1 ? "" : "s"}
          </div>
          <div className="flex items-center gap-2">
            <button
              type="button"
              onClick={onClose}
              className="rounded-xl border border-stone-300 bg-white hover:bg-stone-50 px-4 py-2 font-semibold text-stone-700"
            >
              Close
            </button>
            <button
              type="button"
              disabled={!canSend}
              onClick={() => void handleSend()}
              className="inline-flex items-center gap-1.5 rounded-xl bg-[#4A1221] hover:bg-[#61182C] text-amber-100 px-4 py-2 font-semibold transition disabled:opacity-45"
            >
              <Send className="w-3.5 h-3.5 text-amber-300" />
              {isSending ? "Sending..." : `Send Invitations (${targetCount})`}
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};
