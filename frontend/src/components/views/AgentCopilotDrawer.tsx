import React, { useEffect, useRef, useState } from "react";
import {
  AlertCircle,
  ArrowRight,
  Bot,
  CheckCircle2,
  ChevronDown,
  ChevronUp,
  Loader2,
  Send,
  Sparkles,
  Square,
  SquarePen,
  X,
} from "lucide-react";
import { api } from "../../api/client";
import type { AgentSeatDiff, WeddingState } from "../../types/wedding";

interface ToolStep {
  id: string;
  tool: string;
  status: "running" | "success" | "error";
}

interface ChatMessage {
  id: string;
  role: "user" | "assistant";
  content: string;
  statusLabel?: string;
  isStreaming?: boolean;
  tools?: ToolStep[];
  seatDiff?: AgentSeatDiff | null;
  stateVersion?: number;
}

interface AgentCopilotDrawerProps {
  weddingId: string;
  currentVersion: number;
  onClose: () => void;
  onStateUpdated: (next: WeddingState) => void;
}

const TOOL_LABELS: Record<string, string> = {
  get_wedding_overview: "Reading reception overview",
  search_guests: "Searching guest roster",
  list_tables: "Scanning venue tables & thermal zones",
  get_table_details: "Inspecting table seating",
  validate_current_plan: "Validating hard constraints (H1–H7)",
  move_families_from_zone: "Relocating families & checking constraints",
  mark_family_arrived_and_seat: "Confirming arrival & seating family",
  add_new_guest_and_seat: "Adding walk-in guest & finding a seat",
  update_guest_rsvp: "Updating RSVP status & re-solving",
  manual_move_guest: "Moving guest to requested table",
  swap_tables: "Swapping all guests between two tables",
  move_table_guests: "Moving all guests to target table",
  run_seating_optimiser: "Running OR-Tools seating optimizer",
  update_table_settings: "Updating table configuration",
  list_state_history: "Checking state version history",
  rollback_to_version: "Rolling back state delta",
  mark_guests_declined_and_reseat: "Marking cancellation & freeing seats",
  send_guest_invitations: "Sending email invitations & QR passes",
};

function makeWelcomeMessage(currentVersion: number): ChatMessage {
  return {
    id: `welcome-${Date.now()}`,
    role: "assistant",
    content:
      "Hi! Ask me to seat arriving families, move families out of draught tables, validate hard constraints, search guests, send invitations, or roll back changes.",
    stateVersion: currentVersion,
  };
}

function getStorageKey(weddingId: string): string {
  return `shaadi_copilot_chat_v2_${weddingId || "default"}`;
}

function loadSavedMessages(weddingId: string, currentVersion: number): ChatMessage[] {
  try {
    const raw = localStorage.getItem(getStorageKey(weddingId));
    if (!raw) return [makeWelcomeMessage(currentVersion)];
    const parsed = JSON.parse(raw) as ChatMessage[];
    if (!Array.isArray(parsed) || parsed.length === 0) {
      return [makeWelcomeMessage(currentVersion)];
    }
    return parsed.map((m) => ({ ...m, isStreaming: false, statusLabel: undefined }));
  } catch {
    return [makeWelcomeMessage(currentVersion)];
  }
}

/** Lightweight safe markdown renderer for bold, inline code, bullets, and numbered lists. */
const FormattedMessage: React.FC<{ content: string }> = ({ content }) => {
  const renderInline = (text: string, keyPrefix: string) => {
    const parts = text.split(/(\*\*[^*]+\*\*|`[^`]+`)/g);
    return parts.map((part, idx) => {
      if (part.startsWith("**") && part.endsWith("**") && part.length > 4) {
        return (
          <strong key={`${keyPrefix}-${idx}`} className="font-semibold text-[#3D0F1C]">
            {part.slice(2, -2)}
          </strong>
        );
      }
      if (part.startsWith("`") && part.endsWith("`") && part.length > 2) {
        return (
          <code
            key={`${keyPrefix}-${idx}`}
            className="rounded bg-stone-100 px-1 py-0.5 font-mono text-[10px] text-[#4A1221]"
          >
            {part.slice(1, -1)}
          </code>
        );
      }
      return <React.Fragment key={`${keyPrefix}-${idx}`}>{part}</React.Fragment>;
    });
  };

  const lines = content.split("\n");
  return (
    <div className="space-y-1">
      {lines.map((line, i) => {
        const bullet = line.match(/^\s*[-*]\s+(.*)$/);
        if (bullet) {
          return (
            <div key={i} className="flex items-start gap-1.5 pl-1">
              <span className="mt-1.5 h-1 w-1 shrink-0 rounded-full bg-[#4A1221]/60" />
              <span>{renderInline(bullet[1], `b-${i}`)}</span>
            </div>
          );
        }
        const numbered = line.match(/^\s*(\d+\.)\s+(.*)$/);
        if (numbered) {
          return (
            <div key={i} className="flex items-start gap-1.5 pl-0.5">
              <span className="shrink-0 font-semibold text-[#4A1221]">{numbered[1]}</span>
              <span>{renderInline(numbered[2], `n-${i}`)}</span>
            </div>
          );
        }
        if (!line.trim()) {
          return <div key={i} className="h-1" />;
        }
        return <div key={i}>{renderInline(line, `p-${i}`)}</div>;
      })}
    </div>
  );
};

const ToolActivityList: React.FC<{ tools: ToolStep[]; isStreaming?: boolean }> = ({
  tools,
  isStreaming,
}) => {
  const [expanded, setExpanded] = useState(true);
  if (!tools.length) return null;

  const hasRunning = tools.some((t) => t.status === "running");
  const showItems = isStreaming || hasRunning || expanded;

  return (
    <div className="mb-2 rounded-lg border border-stone-200/90 bg-stone-50/90 overflow-hidden">
      <button
        type="button"
        onClick={() => setExpanded((v) => !v)}
        className="w-full flex items-center justify-between px-2.5 py-1.5 text-[10px] font-medium text-stone-600 hover:bg-stone-100/70"
      >
        <span className="inline-flex items-center gap-1.5">
          {hasRunning ? (
            <Loader2 className="w-3 h-3 animate-spin text-[#4A1221]" />
          ) : (
            <CheckCircle2 className="w-3 h-3 text-emerald-600" />
          )}
          {hasRunning
            ? TOOL_LABELS[tools.find((t) => t.status === "running")?.tool ?? ""] ??
              "Working..."
            : `Used ${tools.length} tool${tools.length === 1 ? "" : "s"}`}
        </span>
        {showItems ? (
          <ChevronUp className="w-3 h-3 text-stone-400" />
        ) : (
          <ChevronDown className="w-3 h-3 text-stone-400" />
        )}
      </button>

      {showItems && (
        <div className="border-t border-stone-200/70 px-2.5 py-1.5 space-y-1">
          {tools.map((step) => (
            <div
              key={step.id}
              className="flex items-center justify-between gap-2 text-[10px] text-stone-700"
            >
              <span className="inline-flex items-center gap-1.5 min-w-0 truncate">
                {step.status === "running" && (
                  <Loader2 className="w-2.5 h-2.5 shrink-0 animate-spin text-amber-700" />
                )}
                {step.status === "success" && (
                  <CheckCircle2 className="w-2.5 h-2.5 shrink-0 text-emerald-600" />
                )}
                {step.status === "error" && (
                  <AlertCircle className="w-2.5 h-2.5 shrink-0 text-rose-600" />
                )}
                <span className="truncate">{TOOL_LABELS[step.tool] ?? step.tool}</span>
              </span>
              <span className="shrink-0 font-mono text-[9px] text-stone-400">
                {step.tool}
              </span>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};

const SeatDiffCard: React.FC<{ diff: AgentSeatDiff }> = ({ diff }) => {
  const [showAll, setShowAll] = useState(false);
  const totalChanged = diff.added_count + diff.moved_count + diff.removed_count;
  if (totalChanged === 0) return null;

  const visibleRows = showAll ? diff.diffs : diff.diffs.slice(0, 8);
  const hasMore = diff.diffs.length > 8;

  return (
    <div className="mt-2.5 rounded-xl border border-[#C9A96E]/60 bg-[#FAF5EB] p-2.5 space-y-2">
      <div className="flex items-center justify-between">
        <span className="text-[11px] font-bold text-[#3D0F1C]">
          Seating Changes ({totalChanged} guest{totalChanged === 1 ? "" : "s"})
        </span>
      </div>

      <div className="grid grid-cols-4 gap-1 text-center text-[10px]">
        <div className="rounded-lg bg-white py-1 border border-emerald-200">
          <div className="font-bold text-emerald-700">+{diff.added_count}</div>
          <div className="text-[9px] text-stone-500">Added</div>
        </div>
        <div className="rounded-lg bg-white py-1 border border-amber-200">
          <div className="font-bold text-amber-700">{diff.moved_count}</div>
          <div className="text-[9px] text-stone-500">Moved</div>
        </div>
        <div className="rounded-lg bg-white py-1 border border-rose-200">
          <div className="font-bold text-rose-700">-{diff.removed_count}</div>
          <div className="text-[9px] text-stone-500">Out</div>
        </div>
        <div className="rounded-lg bg-white py-1 border border-stone-200">
          <div className="font-bold text-stone-700">{diff.unchanged_count}</div>
          <div className="text-[9px] text-stone-500">Kept</div>
        </div>
      </div>

      {diff.diffs.length > 0 && (
        <div className="max-h-44 overflow-y-auto rounded-lg border border-amber-200/80 bg-white divide-y divide-stone-100 text-[10px]">
          {visibleRows.map((row) => (
            <div
              key={`${row.guest_id}-${row.change_type}`}
              className="px-2 py-1.5 flex items-center justify-between gap-2"
            >
              <div className="min-w-0">
                <div className="font-medium text-stone-800 truncate">{row.guest_name}</div>
                {row.group && (
                  <div className="text-[9px] text-stone-500 truncate">{row.group}</div>
                )}
              </div>
              <span className="shrink-0 font-semibold inline-flex items-center gap-0.5">
                {row.change_type === "added" && (
                  <span className="rounded bg-emerald-50 border border-emerald-200 px-1.5 py-0.5 text-emerald-700">
                    + T{row.to_table_number}
                  </span>
                )}
                {row.change_type === "moved" && (
                  <span className="rounded bg-amber-50 border border-amber-200 px-1.5 py-0.5 text-amber-800 inline-flex items-center gap-0.5">
                    T{row.from_table_number}
                    <ArrowRight className="w-2.5 h-2.5" />
                    T{row.to_table_number}
                  </span>
                )}
                {row.change_type === "removed" && (
                  <span className="rounded bg-rose-50 border border-rose-200 px-1.5 py-0.5 text-rose-700">
                    T{row.from_table_number} → Out
                  </span>
                )}
              </span>
            </div>
          ))}
        </div>
      )}

      {hasMore && (
        <button
          type="button"
          onClick={() => setShowAll((v) => !v)}
          className="w-full text-[10px] font-semibold text-[#4A1221] hover:underline py-0.5"
        >
          {showAll ? "Show fewer" : `Show all ${diff.diffs.length} changes`}
        </button>
      )}
    </div>
  );
};

export const AgentCopilotDrawer: React.FC<AgentCopilotDrawerProps> = ({
  weddingId,
  currentVersion,
  onClose,
  onStateUpdated,
}) => {
  const [messages, setMessages] = useState<ChatMessage[]>(() =>
    loadSavedMessages(weddingId, currentVersion)
  );
  const [input, setInput] = useState("");
  const [sending, setSending] = useState(false);
  const scrollEndRef = useRef<HTMLDivElement | null>(null);
  const abortRef = useRef<AbortController | null>(null);

  useEffect(() => {
    setMessages(loadSavedMessages(weddingId, currentVersion));
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [weddingId]);

  useEffect(() => {
    try {
      const toSave = messages.filter((m) => !m.isStreaming);
      localStorage.setItem(getStorageKey(weddingId), JSON.stringify(toSave.slice(-60)));
    } catch {
      // ignore storage quota errors
    }
  }, [messages, weddingId]);

  useEffect(() => {
    scrollEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, sending]);

  useEffect(() => {
    return () => {
      abortRef.current?.abort();
    };
  }, []);

  const handleNewChat = () => {
    abortRef.current?.abort();
    setSending(false);
    const fresh = [makeWelcomeMessage(currentVersion)];
    setMessages(fresh);
    try {
      localStorage.setItem(getStorageKey(weddingId), JSON.stringify(fresh));
    } catch {
      // ignore
    }
  };

  const handleStop = () => {
    abortRef.current?.abort();
    setSending(false);
    setMessages((prev) =>
      prev.map((m) =>
        m.isStreaming
          ? {
              ...m,
              isStreaming: false,
              statusLabel: undefined,
              content: m.content || "Stopped.",
              tools: m.tools?.map((t) =>
                t.status === "running" ? { ...t, status: "error" } : t
              ),
            }
          : m
      )
    );
  };

  const sendMessage = async (text: string) => {
    const trimmed = text.trim();
    if (!trimmed || sending) return;

    const historyPayload = messages
      .filter((m) => !m.isStreaming && m.content.trim())
      .map((m) => ({ role: m.role, content: m.content }));

    const userMsg: ChatMessage = {
      id: `u-${Date.now()}`,
      role: "user",
      content: trimmed,
    };
    const assistantId = `a-${Date.now() + 1}`;
    const assistantPlaceholder: ChatMessage = {
      id: assistantId,
      role: "assistant",
      content: "",
      statusLabel: "Thinking...",
      isStreaming: true,
      tools: [],
    };

    setMessages((prev) => [...prev, userMsg, assistantPlaceholder]);
    setInput("");
    setSending(true);

    const controller = new AbortController();
    abortRef.current = controller;

    try {
      await api.agentChatStream(
        trimmed,
        historyPayload,
        (ev) => {
          if (ev.type === "status") {
            setMessages((prev) =>
              prev.map((m) =>
                m.id === assistantId ? { ...m, statusLabel: ev.label } : m
              )
            );
          } else if (ev.type === "tool_start") {
            setMessages((prev) =>
              prev.map((m) => {
                if (m.id !== assistantId) return m;
                const existing = m.tools ?? [];
                if (existing.some((t) => t.id === ev.tool_use_id)) return m;
                return {
                  ...m,
                  statusLabel: TOOL_LABELS[ev.tool] ?? `Running ${ev.tool}...`,
                  tools: [
                    ...existing,
                    { id: ev.tool_use_id, tool: ev.tool, status: "running" },
                  ],
                };
              })
            );
          } else if (ev.type === "tool_end") {
            setMessages((prev) =>
              prev.map((m) => {
                if (m.id !== assistantId) return m;
                const existing = m.tools ?? [];
                const found = existing.some((t) => t.id === ev.tool_use_id);
                const status = ev.status === "error" ? "error" : "success";
                const updated: ToolStep[] = found
                  ? existing.map((t) =>
                      t.id === ev.tool_use_id ? { ...t, status } : t
                    )
                  : [...existing, { id: ev.tool_use_id, tool: ev.tool, status }];
                return { ...m, tools: updated, statusLabel: "Drafting response..." };
              })
            );
          } else if (ev.type === "text_delta") {
            setMessages((prev) =>
              prev.map((m) =>
                m.id === assistantId
                  ? {
                      ...m,
                      statusLabel: undefined,
                      content: m.content + ev.delta,
                    }
                  : m
              )
            );
          } else if (ev.type === "done") {
            onStateUpdated(ev.payload.state);
            setMessages((prev) =>
              prev.map((m) =>
                m.id === assistantId
                  ? {
                      ...m,
                      isStreaming: false,
                      statusLabel: undefined,
                      content: ev.payload.reply || m.content,
                      stateVersion: ev.payload.state_version,
                      seatDiff: ev.payload.seat_diff ?? null,
                      tools: (m.tools ?? []).map((t) =>
                        t.status === "running" ? { ...t, status: "success" } : t
                      ),
                    }
                  : m
              )
            );
          }
        },
        controller.signal
      );
    } catch (err) {
      if ((err as Error)?.name === "AbortError") return;
      setMessages((prev) =>
        prev.map((m) =>
          m.id === assistantId
            ? {
                ...m,
                isStreaming: false,
                statusLabel: undefined,
                content: `Error: ${err instanceof Error ? err.message : "Agent request failed."}`,
              }
            : m
        )
      );
    } finally {
      setSending(false);
      abortRef.current = null;
    }
  };

  return (
    <div className="fixed top-14 right-3 bottom-3 z-40 w-[410px] max-w-[calc(100vw-24px)] rounded-2xl border border-[#C9A96E]/65 bg-[#FAF5EB] shadow-2xl flex flex-col overflow-hidden">
      <div className="bg-[#3D0F1C] px-4 py-3 text-amber-50 flex items-center justify-between border-b border-amber-400/30">
        <div className="flex items-center gap-2">
          <Bot className="w-4 h-4 text-amber-300" />
          <div>
            <div className="text-sm font-bold text-amber-100">Strands AI Copilot</div>
            <div className="text-[10px] text-amber-200/80">
              Live State v{currentVersion} · Streaming &amp; Delta Rollback
            </div>
          </div>
        </div>
        <div className="flex items-center gap-1">
          <button
            type="button"
            onClick={handleNewChat}
            title="New Chat"
            className="inline-flex items-center gap-1 rounded-lg px-2 py-1 text-[11px] font-medium hover:bg-white/10 text-amber-100 transition"
          >
            <SquarePen className="w-3.5 h-3.5" />
            <span>New</span>
          </button>
          <button
            type="button"
            onClick={onClose}
            title="Close"
            className="p-1.5 rounded-lg hover:bg-white/10 text-amber-200 transition"
          >
            <X className="w-4 h-4" />
          </button>
        </div>
      </div>

      <div className="flex-1 overflow-y-auto p-3 space-y-2.5 text-xs">
        {messages.map((m) => (
          <div
            key={m.id}
            className={`rounded-xl px-3 py-2.5 leading-relaxed ${
              m.role === "user"
                ? "ml-10 bg-[#4A1221] text-amber-50"
                : "mr-3 bg-white border border-stone-200 text-[#2D1E17] shadow-sm"
            }`}
          >
            {m.role === "assistant" && m.tools && m.tools.length > 0 && (
              <ToolActivityList tools={m.tools} isStreaming={m.isStreaming} />
            )}

            {m.role === "assistant" && m.isStreaming && !m.content && (
              <div className="flex items-center gap-2 text-stone-500 py-0.5">
                <span className="inline-flex gap-1">
                  <span className="h-1.5 w-1.5 rounded-full bg-[#4A1221]/60 animate-bounce [animation-delay:-0.2s]" />
                  <span className="h-1.5 w-1.5 rounded-full bg-[#4A1221]/60 animate-bounce [animation-delay:-0.1s]" />
                  <span className="h-1.5 w-1.5 rounded-full bg-[#4A1221]/60 animate-bounce" />
                </span>
                <span className="text-[11px]">{m.statusLabel ?? "Thinking..."}</span>
              </div>
            )}

            {m.content && (
              <div>
                {m.role === "assistant" ? (
                  <FormattedMessage content={m.content} />
                ) : (
                  <div className="whitespace-pre-wrap">{m.content}</div>
                )}
                {m.isStreaming && (
                  <span className="inline-block w-1.5 h-3.5 ml-0.5 align-middle bg-[#4A1221]/70 animate-pulse" />
                )}
              </div>
            )}

            {m.role === "assistant" && m.seatDiff && !m.isStreaming && (
              <SeatDiffCard diff={m.seatDiff} />
            )}

            {m.role === "assistant" && !m.isStreaming && m.stateVersion && (
              <div className="mt-2 pt-1.5 border-t border-stone-100 flex items-center justify-between text-[10px] text-stone-500">
                <span className="inline-flex items-center gap-1 rounded bg-amber-50 px-1.5 py-0.5 text-[#4A1221] font-semibold">
                  <Sparkles className="w-2.5 h-2.5" /> v{m.stateVersion}
                </span>
              </div>
            )}
          </div>
        ))}
        <div ref={scrollEndRef} />
      </div>

      <form
        onSubmit={(e) => {
          e.preventDefault();
          void sendMessage(input);
        }}
        className="p-2.5 border-t border-amber-900/15 bg-white flex items-center gap-2"
      >
        <input
          type="text"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          disabled={sending}
          placeholder="Ask to seat, move, validate, or undo..."
          className="flex-1 rounded-xl border border-stone-300 px-3 py-2 text-xs focus:outline-none focus:border-[#4A1221] disabled:bg-stone-50"
        />
        {sending ? (
          <button
            type="button"
            onClick={handleStop}
            title="Stop"
            className="rounded-xl bg-rose-700 hover:bg-rose-800 text-white p-2 transition"
          >
            <Square className="w-4 h-4 fill-current" />
          </button>
        ) : (
          <button
            type="submit"
            disabled={!input.trim()}
            className="rounded-xl bg-[#4A1221] hover:bg-[#61182C] disabled:opacity-50 text-amber-100 p-2 transition"
          >
            <Send className="w-4 h-4" />
          </button>
        )}
      </form>
    </div>
  );
};
