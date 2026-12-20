import React, { useCallback, useEffect, useMemo, useState } from "react";
import {
  Bot,
  CalendarPlus,
  CheckCircle2,
  Compass,
  Eye,
  EyeOff,
  History,
  LogOut,
  Mail,
  MoreHorizontal,
  QrCode,
  Search,
  SlidersHorizontal,
  Sparkles,
  Trash2,
  Undo2,
  Users,
  X,
} from "lucide-react";
import { api } from "./api/client";
import {
  completeCognitoCallbackIfPresent,
  getStoredSession,
  startCognitoLogout,
} from "./auth/cognitoAuth";
import { MarigoldIcon } from "./components/common/Icons";
import { VenueDiorama } from "./components/diorama/VenueDiorama";
import { SidePanel } from "./components/panels/SidePanel";
import { AdminQrScannerModal } from "./components/views/AdminQrScannerModal";
import { AgentCopilotDrawer } from "./components/views/AgentCopilotDrawer";
import { GuestsManagerDrawer } from "./components/views/GuestsManagerDrawer";
import { LateRsvpModal } from "./components/views/LateRsvpModal";
import { OnboardingAuthGate } from "./components/views/OnboardingAuthGate";
import { OnboardingCsvSetup } from "./components/views/OnboardingCsvSetup";
import { PublicRsvpView } from "./components/views/PublicRsvpView";
import { SendInvitationsModal } from "./components/views/SendInvitationsModal";
import { StateHistoryDrawer } from "./components/views/StateHistoryDrawer";
import type {
  AuthConfig,
  ConstraintViolation,
  Guest,
  InvitationSendResponse,
  Opening,
  RsvpStatus,
  SolverWeights,
  TableConfig,
  WeddingState,
} from "./types/wedding";

type ActiveMode = "seating" | "venue" | "guests";

export function App() {
  const [state, setState] = useState<WeddingState | null>(null);
  const [loadError, setLoadError] = useState<string | null>(null);
  const [isBusy, setIsBusy] = useState(false);

  const [activeMode, setActiveMode] = useState<ActiveMode>("seating");
  const [tableDragEnabled, setTableDragEnabled] = useState(false);
  const [showPlanDrawer, setShowPlanDrawer] = useState(false);
  const [showMoreMenu, setShowMoreMenu] = useState(false);
  const [selectedTableId, setSelectedTableId] = useState<string | null>(null);
  const [selectedGuestId, setSelectedGuestId] = useState<string | null>(null);
  const [searchQuery, setSearchQuery] = useState("");
  const [showSearchInput, setShowSearchInput] = useState(false);

  const [previewProposal, setPreviewProposal] = useState(true);
  const [reducedMotion, setReducedMotion] = useState<boolean>(() =>
    typeof window !== "undefined"
      ? window.matchMedia?.("(prefers-reduced-motion: reduce)").matches ?? false
      : false
  );

  const [showLateRsvpModal, setShowLateRsvpModal] = useState(false);
  const [showInvitationsModal, setShowInvitationsModal] = useState(false);
  const [showCopilot, setShowCopilot] = useState(false);
  const [showHistory, setShowHistory] = useState(false);
  const [showScannerModal, setShowScannerModal] = useState(false);
  const [showClearSignoutConfirm, setShowClearSignoutConfirm] = useState(false);
  const [inviteToast, setInviteToast] = useState<InvitationSendResponse | null>(null);
  const [authConfig, setAuthConfig] = useState<AuthConfig | null>(null);
  const [authChecked, setAuthChecked] = useState(false);
  const [isAuthenticated, setIsAuthenticated] = useState(false);
  const [needsCsvOnboarding, setNeedsCsvOnboarding] = useState(false);
  const [organizerEmail, setOrganizerEmail] = useState("organizer@shaadi-solver");

  const publicRsvpParams = useMemo(() => {
    if (typeof window === "undefined") return { token: null, choice: null };
    const qs = new URLSearchParams(window.location.search);
    return { token: qs.get("rsvp_token"), choice: qs.get("choice") };
  }, []);

  const [manualError, setManualError] = useState<{
    message: string;
    violations: ConstraintViolation[];
  } | null>(null);

  const [undoStack, setUndoStack] = useState<
    Array<{ guestId: string; prevTableId: string; applyTo: "approved" | "draft" }>
  >([]);

  const refreshState = useCallback(async () => {
    try {
      const next = await api.getState();
      setState(next);
      setLoadError(null);
    } catch (err) {
      setLoadError(err instanceof Error ? err.message : "Failed to connect to backend API.");
    }
  }, []);

  const loadWorkspaceAfterAuth = useCallback(async () => {
    const me = await api.getAuthMe();
    setOrganizerEmail(me.user.email || getStoredSession()?.email || "organizer@shaadi-solver");
    setIsAuthenticated(true);
    if (!me.has_wedding) {
      setNeedsCsvOnboarding(true);
      setState(null);
      setLoadError(null);
      return;
    }
    setNeedsCsvOnboarding(false);
    await refreshState();
  }, [refreshState]);

  useEffect(() => {
    let active = true;
    void (async () => {
      try {
        const cfg = await api.getAuthConfig();
        if (!active) return;
        setAuthConfig(cfg);
        if (cfg.cognito_enabled) {
          await completeCognitoCallbackIfPresent(cfg);
        }
        const sess = getStoredSession();
        if (sess) {
          try {
            await loadWorkspaceAfterAuth();
          } catch {
            startCognitoLogout(null);
            if (active) {
              setIsAuthenticated(false);
              setNeedsCsvOnboarding(false);
            }
          }
        }
      } catch (err) {
        if (active) {
          setLoadError(err instanceof Error ? err.message : "Failed to initialize auth.");
        }
      } finally {
        if (active) setAuthChecked(true);
      }
    })();
    return () => {
      active = false;
    };
  }, [loadWorkspaceAfterAuth]);

  const activePlan = useMemo(() => {
    if (!state) return null;
    if (
      state.draft_proposal &&
      previewProposal &&
      state.draft_proposal.proposed_plan.solve_status !== "INFEASIBLE"
    ) {
      return state.draft_proposal.proposed_plan;
    }
    return state.approved_plan;
  }, [state, previewProposal]);

  const runAction = async (fn: () => Promise<WeddingState>) => {
    setIsBusy(true);
    try {
      const updated = await fn();
      setState(updated);
      setManualError(null);
    } catch (err) {
      setManualError({
        message: err instanceof Error ? err.message : "Operation failed.",
        violations: [],
      });
    } finally {
      setIsBusy(false);
    }
  };

  const handleManualMoveGuest = async (guestId: string, targetTableId: string) => {
    if (!state || !activePlan) return;
    const prevTableId = activePlan.assignments[guestId];
    const applyTo =
      state.draft_proposal &&
      previewProposal &&
      state.draft_proposal.proposed_plan.solve_status !== "INFEASIBLE"
        ? "draft"
        : "approved";

    setIsBusy(true);
    try {
      const res = await api.manualMove({
        guest_id: guestId,
        target_table_id: targetTableId,
        apply_to: applyTo,
      });
      if (!res.allowed) {
        setManualError({
          message: res.message,
          violations: res.violations,
        });
        return;
      }
      setManualError(null);
      if (prevTableId && prevTableId !== targetTableId) {
        setUndoStack((prev) => [...prev.slice(-14), { guestId, prevTableId, applyTo }]);
      }
      await refreshState();
    } catch (err) {
      setManualError({
        message: err instanceof Error ? err.message : "Failed to move guest.",
        violations: [],
      });
    } finally {
      setIsBusy(false);
    }
  };

  const handleUndoMove = async () => {
    const last = undoStack[undoStack.length - 1];
    if (!last) return;
    setIsBusy(true);
    try {
      const res = await api.manualMove({
        guest_id: last.guestId,
        target_table_id: last.prevTableId,
        apply_to: last.applyTo,
      });
      if (res.allowed) {
        setUndoStack((prev) => prev.slice(0, -1));
        setManualError(null);
        await refreshState();
      } else {
        setManualError({ message: res.message, violations: res.violations });
      }
    } finally {
      setIsBusy(false);
    }
  };

  const handleRepositionTable = async (tableId: string, newX: number, newY: number) => {
    if (!state) return;
    const t = state.venue.tables.find((item) => item.table_id === tableId);
    if (!t) return;
    await runAction(() => api.updateTable(tableId, { ...t, x: newX, y: newY }));
  };

  const handleUpdateTable = async (table: TableConfig) => {
    await runAction(() => api.updateTable(table.table_id, table));
  };

  const handleDeleteTable = async (tableId: string) => {
    setSelectedTableId(null);
    await runAction(() => api.deleteTable(tableId));
  };

  const handleUpdateVenue = async (venue: WeddingState["venue"]) => {
    await runAction(() => api.updateVenue(venue));
  };

  const handleAddTable = async (table: TableConfig) => {
    await runAction(async () => {
      const next = await api.addTable(table);
      setSelectedTableId(table.table_id);
      return next;
    });
  };

  const handleAddOpening = async (opening: Opening) => {
    await runAction(() => api.addOpening(opening));
  };

  const handleDeleteOpening = async (openingId: string) => {
    await runAction(() => api.deleteOpening(openingId));
  };

  const handleSaveGuest = async (guest: Guest) => {
    await runAction(() => api.updateGuest(guest.guest_id, guest));
  };

  const handleSignOutOnly = () => {
    setUndoStack([]);
    setSelectedGuestId(null);
    setSelectedTableId(null);
    setInviteToast(null);
    setManualError(null);
    setShowHistory(false);
    setShowCopilot(false);
    setShowScannerModal(false);
    setShowInvitationsModal(false);
    setShowLateRsvpModal(false);
    setShowPlanDrawer(false);
    setActiveMode("seating");
    setNeedsCsvOnboarding(false);
    setIsAuthenticated(false);
    setState(null);
    startCognitoLogout(authConfig);
  };

  const handleSignOutAndClearData = async () => {
    setIsBusy(true);
    try {
      await api.clearUserData();
      setShowClearSignoutConfirm(false);
      handleSignOutOnly();
    } catch (err) {
      setShowClearSignoutConfirm(false);
      setManualError({
        message: err instanceof Error ? err.message : "Failed to clear user data from database.",
        violations: [],
      });
    } finally {
      setIsBusy(false);
    }
  };

  const handleOptimise = async (
    weights: SolverWeights,
    preserveExisting: boolean,
    asProposal: boolean
  ) => {
    setUndoStack([]);
    await runAction(async () => {
      const next = await api.solve({
        weights,
        preserve_existing: preserveExisting,
        as_proposal: asProposal,
      });
      if (next.draft_proposal) setPreviewProposal(true);
      return next;
    });
  };

  const handleLateRsvpSubmit = async (payload: {
    new_guests: Guest[];
    status_updates: Record<string, RsvpStatus>;
  }) => {
    setUndoStack([]);
    await runAction(async () => {
      const next = await api.handleLateRsvp({
        ...payload,
        weights: state?.solver_weights,
      });
      setPreviewProposal(true);
      setSelectedTableId(null);
      setSelectedGuestId(null);
      setActiveMode("seating");
      return next;
    });
  };

  if (publicRsvpParams.token) {
    return (
      <PublicRsvpView
        token={publicRsvpParams.token}
        initialChoice={publicRsvpParams.choice}
      />
    );
  }

  if (!authChecked) {
    return (
      <div className="min-h-screen bg-[#0D1829] text-amber-100 flex items-center justify-center">
        <div className="text-center space-y-2">
          <div className="font-display text-3xl font-bold text-amber-200">
            Shaadi Seating Solver
          </div>
          <p className="text-xs text-amber-200/70">Checking organizer session...</p>
        </div>
      </div>
    );
  }

  if (!isAuthenticated && !loadError) {
    return (
      <OnboardingAuthGate
        authConfig={authConfig}
        onAuthenticated={loadWorkspaceAfterAuth}
      />
    );
  }

  if (isAuthenticated && needsCsvOnboarding && !loadError) {
    return (
      <OnboardingCsvSetup
        organizerEmail={organizerEmail}
        onOnboardingComplete={(nextState) => {
          setState(nextState);
          setNeedsCsvOnboarding(false);
          setLoadError(null);
        }}
        onSignOut={handleSignOutOnly}
      />
    );
  }

  if (loadError) {
    return (
      <div className="min-h-screen bg-[#0D1829] text-amber-50 flex items-center justify-center p-6">
        <div className="max-w-md rounded-2xl border border-amber-400/35 bg-[#1B0910] p-6 text-center space-y-3 shadow-2xl">
          <h1 className="font-display text-2xl font-bold text-amber-200">
            Shaadi Seating Solver
          </h1>
          <p className="text-sm text-amber-100/80">
            Could not connect to the local backend engine: {loadError}
          </p>
          <button
            type="button"
            onClick={() => void refreshState()}
            className="rounded-lg bg-amber-400 text-[#2D0A14] px-4 py-2 text-xs font-bold"
          >
            Retry Connection
          </button>
        </div>
      </div>
    );
  }

  if (!state) {
    return (
      <div className="min-h-screen bg-[#0D1829] text-amber-100 flex items-center justify-center">
        <div className="text-center space-y-2">
          <div className="font-display text-3xl font-bold text-amber-200">
            Shaadi Seating Solver
          </div>
          <p className="text-xs text-amber-200/70">
            Illuminating the winter wedding reception hall...
          </p>
        </div>
      </div>
    );
  }

  const confirmedCount = state.guests.filter((g) => g.rsvp_status === "confirmed").length;
  const totalSeats = state.classified_tables.reduce((acc, t) => acc + t.capacity, 0);
  const hasDraftProposal = Boolean(
    state.draft_proposal && state.draft_proposal.proposed_plan.solve_status !== "INFEASIBLE"
  );

  return (
    <div className="relative h-screen w-screen overflow-hidden bg-[#0D1B2E]">
      {/* Full-Viewport 2D Winter Wedding Diorama */}
      <main className="h-full w-full">
        <VenueDiorama
          venue={state.venue}
          classifiedTables={state.classified_tables}
          thermalField={state.thermal_field}
          guests={state.guests}
          activePlan={activePlan}
          proposalDiffs={
            state.draft_proposal && previewProposal ? state.draft_proposal.diffs : undefined
          }
          selectedTableId={selectedTableId}
          selectedGuestId={selectedGuestId}
          searchQuery={searchQuery}
          venueEditMode={tableDragEnabled}
          onToggleTableDrag={() => setTableDragEnabled((v) => !v)}
          reducedMotion={reducedMotion}
          onSelectTable={(tid) => {
            setSelectedGuestId(null);
            setSelectedTableId(tid);
            if (!tid) setShowPlanDrawer(false);
          }}
          onSelectGuest={(gid, tid) => {
            setSelectedTableId(tid);
            setSelectedGuestId(gid);
          }}
          onManualMoveGuest={(gid, targetTid) => void handleManualMoveGuest(gid, targetTid)}
          onRepositionTable={(tid, x, y) => void handleRepositionTable(tid, x, y)}
        />
      </main>

      {/* Whisper-Minimal Floating Top-Left Pill: Title + Compact Search */}
      <div className="fixed top-3 left-3 z-30 flex items-center gap-2 rounded-full border border-[#C9A96E]/55 bg-[#FFFDF8]/90 backdrop-blur-md px-3.5 py-1.5 text-xs text-[#3B1822] shadow-md">
        <MarigoldIcon className="w-4 h-4 text-[#B45309] shrink-0" />
        <span className="font-display text-base font-bold tracking-wide text-[#4A1221] whitespace-nowrap">
          {state.wedding_name}
        </span>
        <span className="text-[11px] text-stone-600 tabular-nums whitespace-nowrap hidden sm:inline">
          · {confirmedCount}/{totalSeats} seats
        </span>

        {showSearchInput || searchQuery ? (
          <div className="relative flex items-center ml-1">
            <Search className="w-3 h-3 text-stone-500 absolute left-2 pointer-events-none" />
            <input
              type="text"
              autoFocus
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              placeholder="Find guest..."
              className="w-36 rounded-full bg-amber-50/70 border border-[#C9A96E]/60 pl-6 pr-6 py-0.5 text-[11px] text-[#3B1822] placeholder:text-stone-400 focus:outline-none focus:border-[#7F1D3A]"
            />
            <button
              type="button"
              onClick={() => {
                setSearchQuery("");
                setShowSearchInput(false);
              }}
              className="absolute right-1.5 text-stone-500 hover:text-[#4A1221]"
              aria-label="Close search"
            >
              <X className="w-3 h-3" />
            </button>
          </div>
        ) : (
          <button
            type="button"
            onClick={() => setShowSearchInput(true)}
            className="p-1 rounded-full hover:bg-amber-100/70 text-[#4A1221]/80 hover:text-[#4A1221] transition"
            title="Find guest"
          >
            <Search className="w-3.5 h-3.5" />
          </button>
        )}
      </div>

      {/* Minimal Floating Top-Right Pill: Core Actions Only */}
      <div className="fixed top-3 right-3 z-30 flex items-center gap-1.5">
        {undoStack.length > 0 && (
          <button
            type="button"
            onClick={() => void handleUndoMove()}
            disabled={isBusy}
            className="inline-flex items-center gap-1 rounded-full border border-[#C9A96E]/55 bg-[#FFFDF8]/92 backdrop-blur-md hover:bg-amber-50 px-3 py-1.5 text-xs font-semibold text-[#3B1822] shadow-md transition"
          >
            <Undo2 className="w-3.5 h-3.5" />
            Undo
          </button>
        )}

        {hasDraftProposal && (
          <button
            type="button"
            onClick={() => setPreviewProposal((p) => !p)}
            className="inline-flex items-center gap-1.5 rounded-full border border-amber-600/40 bg-amber-100/95 backdrop-blur-md px-3 py-1.5 text-xs font-semibold text-[#4A1221] shadow-md transition"
          >
            {previewProposal ? <Eye className="w-3.5 h-3.5" /> : <EyeOff className="w-3.5 h-3.5" />}
            {previewProposal ? "Proposed" : "Approved"}
          </button>
        )}

        <div className="flex items-center gap-1 rounded-full border border-[#C9A96E]/55 bg-[#FFFDF8]/92 backdrop-blur-md p-1 shadow-md text-xs text-[#3B1822]">
          <button
            type="button"
            onClick={() => setActiveMode("guests")}
            className={`inline-flex items-center gap-1.5 rounded-full px-3 py-1 font-medium transition ${
              activeMode === "guests"
                ? "bg-[#4A1221] text-amber-100 font-semibold"
                : "hover:bg-amber-100/70"
            }`}
          >
            <Users className="w-3.5 h-3.5" />
            Guests
          </button>
          <button
            type="button"
            onClick={() => {
              const next = activeMode === "venue" ? "seating" : "venue";
              setActiveMode(next);
              if (next === "venue") {
                setSelectedGuestId(null);
                setSelectedTableId(null);
              } else {
                setTableDragEnabled(false);
              }
            }}
            className={`inline-flex items-center gap-1.5 rounded-full px-3 py-1 font-medium transition ${
              activeMode === "venue"
                ? "bg-sky-700 text-white font-semibold"
                : "hover:bg-amber-100/70"
            }`}
          >
            <Compass className="w-3.5 h-3.5" />
            Venue
          </button>
          <button
            type="button"
            onClick={() => setShowScannerModal(true)}
            disabled={isBusy}
            className={`inline-flex items-center gap-1.5 rounded-full px-3 py-1 font-medium transition ${
              showScannerModal ? "bg-emerald-700 text-white font-semibold" : "hover:bg-amber-100/70"
            }`}
          >
            <QrCode
              className={`w-3.5 h-3.5 ${showScannerModal ? "text-emerald-100" : "text-emerald-700"}`}
            />
            QR Scanner
          </button>
          <button
            type="button"
            onClick={() => setShowLateRsvpModal(true)}
            disabled={isBusy}
            className="inline-flex items-center gap-1.5 rounded-full px-3 py-1 font-medium hover:bg-amber-100/70 transition"
          >
            <CalendarPlus className="w-3.5 h-3.5 text-[#B45309]" />
            Late RSVP
          </button>
          <button
            type="button"
            onClick={() => {
              setShowHistory(false);
              setShowCopilot((v) => !v);
            }}
            className={`inline-flex items-center gap-1.5 rounded-full px-3 py-1 font-medium transition ${
              showCopilot ? "bg-emerald-700 text-white font-semibold" : "hover:bg-amber-100/70"
            }`}
          >
            <Bot className="w-3.5 h-3.5" />
            AI Copilot
          </button>
          <button
            type="button"
            onClick={() =>
              void handleOptimise(state.solver_weights, false, false)
            }
            disabled={isBusy}
            className="inline-flex items-center gap-1.5 rounded-full bg-[#4A1221] hover:bg-[#61182C] text-amber-100 px-3 py-1 font-semibold transition disabled:opacity-50"
          >
            <Sparkles className="w-3.5 h-3.5 text-amber-300" />
            {isBusy ? "Solving..." : "Optimise"}
          </button>

          {/* Quiet Overflow Menu */}
          <div className="relative">
            <button
              type="button"
              onClick={() => setShowMoreMenu((m) => !m)}
              className="p-1.5 rounded-full hover:bg-amber-100/70 text-[#4A1221]/80 transition"
              title="More options"
            >
              <MoreHorizontal className="w-3.5 h-3.5" />
            </button>

            {showMoreMenu && (
              <div
                onMouseLeave={() => setShowMoreMenu(false)}
                className="absolute right-0 mt-2 w-52 rounded-xl border border-[#C9A96E]/60 bg-[#FFFDF8]/98 backdrop-blur-md p-1.5 shadow-2xl text-xs text-[#2D1E17] space-y-0.5"
              >
                <button
                  type="button"
                  onClick={() => {
                    setShowMoreMenu(false);
                    setShowCopilot(false);
                    setShowHistory((v) => !v);
                  }}
                  className="w-full flex items-center gap-2 rounded-lg px-2.5 py-1.5 hover:bg-amber-50 text-left"
                >
                  <History className="w-3.5 h-3.5 text-[#4A1221]" />
                  Delta History (v{state.version ?? 1})
                </button>
                <button
                  type="button"
                  disabled={isBusy}
                  onClick={() => {
                    setShowMoreMenu(false);
                    setShowInvitationsModal(true);
                  }}
                  className="w-full flex items-center gap-2 rounded-lg px-2.5 py-1.5 hover:bg-amber-50 text-left"
                >
                  <Mail className="w-3.5 h-3.5 text-[#4A1221]" />
                  Send Invitations...
                </button>
                <button
                  type="button"
                  onClick={() => {
                    setShowMoreMenu(false);
                    setSelectedTableId(null);
                    setSelectedGuestId(null);
                    setActiveMode("seating");
                    setShowPlanDrawer((v) => !v);
                  }}
                  className="w-full flex items-center gap-2 rounded-lg px-2.5 py-1.5 hover:bg-amber-50 text-left"
                >
                  <SlidersHorizontal className="w-3.5 h-3.5 text-[#B45309]" />
                  Plan &amp; Weights ({state.approved_plan?.metrics.overall_satisfaction_pct ?? "—"}%)
                </button>
                <button
                  type="button"
                  onClick={() => {
                    setShowMoreMenu(false);
                    setReducedMotion((r) => !r);
                  }}
                  className="w-full flex items-center gap-2 rounded-lg px-2.5 py-1.5 hover:bg-amber-50 text-left"
                >
                  <CheckCircle2 className="w-3.5 h-3.5 text-stone-600" />
                  {reducedMotion ? "Enable Animations" : "Reduce Animations"}
                </button>
                <div className="my-1 border-t border-stone-200" />
                <button
                  type="button"
                  onClick={() => {
                    setShowMoreMenu(false);
                    handleSignOutOnly();
                  }}
                  className="w-full flex items-center gap-2 rounded-lg px-2.5 py-1.5 hover:bg-amber-50 text-stone-800 text-left"
                >
                  <LogOut className="w-3.5 h-3.5" />
                  Sign Out
                </button>
                <button
                  type="button"
                  disabled={isBusy}
                  onClick={() => {
                    setShowMoreMenu(false);
                    setShowClearSignoutConfirm(true);
                  }}
                  className="w-full flex items-center gap-2 rounded-lg px-2.5 py-1.5 hover:bg-rose-50 text-rose-800 font-semibold text-left"
                >
                  <Trash2 className="w-3.5 h-3.5" />
                  Sign Out &amp; Clear DB Data
                </button>
              </div>
            )}
          </div>
        </div>
      </div>

      {/* Dismissible Contextual Slide-Over Drawer (Hidden by Default!) */}
      <SidePanel
        state={state}
        mode={activeMode}
        showPlanDrawer={showPlanDrawer}
        activePlan={activePlan}
        selectedTableId={selectedTableId}
        selectedGuestId={selectedGuestId}
        tableDragEnabled={tableDragEnabled}
        manualError={manualError}
        isBusy={isBusy}
        onCloseDrawer={() => {
          setSelectedGuestId(null);
          setSelectedTableId(null);
          setShowPlanDrawer(false);
          if (activeMode === "venue") setActiveMode("seating");
        }}
        onToggleTableDrag={() => setTableDragEnabled((v) => !v)}
        onDismissManualError={() => setManualError(null)}
        onSelectTable={setSelectedTableId}
        onSelectGuest={setSelectedGuestId}
        onManualMoveGuest={(gid, targetTid) => void handleManualMoveGuest(gid, targetTid)}
        onUpdateTable={(t) => void handleUpdateTable(t)}
        onDeleteTable={(tid) => void handleDeleteTable(tid)}
        onUpdateVenue={(v) => void handleUpdateVenue(v)}
        onAddTable={(t) => void handleAddTable(t)}
        onAddOpening={(op) => void handleAddOpening(op)}
        onDeleteOpening={(opId) => void handleDeleteOpening(opId)}
        onSaveGuest={(g) => void handleSaveGuest(g)}
        onOptimise={(w, pres, prop) => void handleOptimise(w, pres, prop)}
        onApproveProposal={() => {
          setUndoStack([]);
          void runAction(() => api.approveProposal());
        }}
        onDiscardProposal={() => void runAction(() => api.discardProposal())}
      />

      {/* Guests Overlay Drawer */}
      {activeMode === "guests" && (
        <GuestsManagerDrawer
          guests={state.guests}
          classifiedTables={state.classified_tables}
          activePlan={activePlan}
          onClose={() => setActiveMode("seating")}
          onLocateGuest={(gid, tid) => {
            setActiveMode("seating");
            if (tid) setSelectedTableId(tid);
            setSelectedGuestId(gid);
          }}
          onCreateGuest={async (g, autoSeat) => {
            let updated = await api.createGuest(g);
            if (autoSeat && g.rsvp_status === "confirmed") {
              updated = await api.solve({
                weights: updated.solver_weights,
                preserve_existing: true,
                as_proposal: false,
              });
              setState(updated);
              setActiveMode("seating");
              if (updated.draft_proposal?.proposed_plan.solve_status === "INFEASIBLE") {
                setSelectedTableId(null);
                setSelectedGuestId(null);
                return;
              }
              const assignedTid = updated.approved_plan?.assignments[g.guest_id];
              if (assignedTid) {
                setSelectedTableId(assignedTid);
                setSelectedGuestId(g.guest_id);
              }
              return;
            }
            setState(updated);
          }}
          onUpdateGuest={async (g) => {
            const updated = await api.updateGuest(g.guest_id, g);
            setState(updated);
          }}
          onDeleteGuest={async (gid) => {
            const updated = await api.deleteGuest(gid);
            if (selectedGuestId === gid) setSelectedGuestId(null);
            setState(updated);
          }}
          onImportComplete={refreshState}
        />
      )}

      {showLateRsvpModal && (
        <LateRsvpModal
          guests={state.guests}
          isBusy={isBusy}
          onClose={() => setShowLateRsvpModal(false)}
          onSubmitLateRsvp={handleLateRsvpSubmit}
        />
      )}

      {showCopilot && (
        <AgentCopilotDrawer
          currentVersion={state.version ?? 1}
          onClose={() => setShowCopilot(false)}
          onStateUpdated={(next) => {
            setState(next);
            setUndoStack([]);
          }}
        />
      )}

      {showHistory && (
        <StateHistoryDrawer
          currentVersion={state.version ?? 1}
          onClose={() => setShowHistory(false)}
          onRolledBack={(next) => {
            setState(next);
            setUndoStack([]);
          }}
        />
      )}

      {showScannerModal && (
        <AdminQrScannerModal
          onClose={() => setShowScannerModal(false)}
          onVerifiedAndUpdated={refreshState}
        />
      )}

      {showInvitationsModal && (
        <SendInvitationsModal
          guests={state.guests}
          emailTestMode={authConfig?.email_test_mode}
          onClose={() => setShowInvitationsModal(false)}
          onSentComplete={async (res) => {
            setInviteToast(res);
            await refreshState();
          }}
        />
      )}

      {showClearSignoutConfirm && (
        <div className="fixed inset-0 z-50 bg-black/55 backdrop-blur-sm flex items-center justify-center p-4">
          <div className="w-full max-w-md rounded-2xl border border-rose-300 bg-[#FAF5EB] text-[#2D1E17] shadow-2xl overflow-hidden">
            <div className="bg-[#3D0F1C] px-5 py-3.5 text-amber-50 flex items-center justify-between">
              <div className="flex items-center gap-2 font-display text-base font-bold text-amber-100">
                <Trash2 className="w-4 h-4 text-rose-300" />
                Sign Out &amp; Clear Database Data
              </div>
              <button
                type="button"
                onClick={() => setShowClearSignoutConfirm(false)}
                className="text-amber-200 hover:text-white"
              >
                <X className="w-4 h-4" />
              </button>
            </div>
            <div className="p-5 space-y-4 text-xs">
              <p className="text-stone-700 leading-relaxed">
                This will permanently delete all wedding guests, seating plans, delta history, and RSVP/QR pass records saved for the logged-in organizer in the database, then sign you out.
              </p>
              <div className="flex items-center justify-end gap-2">
                <button
                  type="button"
                  disabled={isBusy}
                  onClick={() => setShowClearSignoutConfirm(false)}
                  className="rounded-xl border border-stone-300 bg-white hover:bg-stone-50 px-4 py-2 font-semibold text-stone-700"
                >
                  Cancel
                </button>
                <button
                  type="button"
                  disabled={isBusy}
                  onClick={() => void handleSignOutAndClearData()}
                  className="inline-flex items-center gap-1.5 rounded-xl bg-rose-700 hover:bg-rose-800 text-white px-4 py-2 font-semibold disabled:opacity-50"
                >
                  <Trash2 className="w-3.5 h-3.5" />
                  {isBusy ? "Clearing..." : "Clear All DB Data & Sign Out"}
                </button>
              </div>
            </div>
          </div>
        </div>
      )}

      {inviteToast && (
        <div className="fixed bottom-4 right-4 z-50 max-w-sm rounded-2xl border border-[#C9A96E] bg-[#FFFDF8] shadow-2xl p-4 text-xs text-[#2D1E17]">
          <div className="flex items-start justify-between gap-2">
            <div className="font-bold text-[#4A1221]">
              Invitations Processed ({inviteToast.delivery_transport?.toUpperCase()})
            </div>
            <button
              type="button"
              onClick={() => setInviteToast(null)}
              className="text-stone-400 hover:text-stone-700"
            >
              <X className="w-4 h-4" />
            </button>
          </div>
          <div className="mt-1 text-stone-700">
            Sent: <strong>{inviteToast.sent_count}</strong> · Queued:{" "}
            <strong>{inviteToast.queued_count}</strong> · Skipped:{" "}
            <strong>{inviteToast.skipped_count}</strong>
            {inviteToast.test_mode ? " (@gmail.com only in EMAIL_TEST_MODE)" : ""}
          </div>
          {inviteToast.notice && (
            <div className="mt-1.5 rounded-lg bg-amber-50 border border-amber-200 p-2 text-[11px] text-amber-900">
              {inviteToast.notice}
            </div>
          )}
        </div>
      )}
    </div>
  );
}

export default App;
