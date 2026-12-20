import React, { useState } from "react";
import { Bot, Send, Sparkles, Terminal, X } from "lucide-react";
import { api } from "../../api/client";
import type { WeddingState } from "../../types/wedding";

interface ChatMessage {
  role: "user" | "assistant";
  content: string;
  usedBedrock?: boolean;
  stateVersion?: number;
  actions?: Array<Record<string, unknown>>;
}

interface AgentCopilotDrawerProps {
  currentVersion: number;
  onClose: () => void;
  onStateUpdated: (next: WeddingState) => void;
}

const QUICK_PROMPTS = [
  "The Kapoor family just arrived, find seats for them",
  "That's not the Kapoor family, that's the Srivastava family",
  "Sudhar Raj can't come at the last moment",
  "Send my entry invitation email",
];

export const AgentCopilotDrawer: React.FC<AgentCopilotDrawerProps> = ({
  currentVersion,
  onClose,
  onStateUpdated,
}) => {
  const [messages, setMessages] = useState<ChatMessage[]>([
    {
      role: "assistant",
      content:
        "Namaste! I am your AWS Strands Operations Copilot. Ask me to seat arriving families, move guests, send QR invitations, or roll back mistakes using our delta history.",
      stateVersion: currentVersion,
    },
  ]);
  const [input, setInput] = useState("");
  const [sending, setSending] = useState(false);

  const sendMessage = async (text: string) => {
    const trimmed = text.trim();
    if (!trimmed || sending) return;
    const nextHistory = messages.map((m) => ({ role: m.role, content: m.content }));
    setMessages((prev) => [...prev, { role: "user", content: trimmed }]);
    setInput("");
    setSending(true);
    try {
      const res = await api.agentChat(trimmed, nextHistory);
      onStateUpdated(res.state);
      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: res.reply,
          usedBedrock: res.used_bedrock,
          stateVersion: res.state_version,
          actions: res.actions_taken,
        },
      ]);
    } catch (err) {
      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: `Error: ${err instanceof Error ? err.message : "Agent request failed."}`,
        },
      ]);
    } finally {
      setSending(false);
    }
  };

  return (
    <div className="fixed top-14 right-3 bottom-3 z-40 w-[390px] max-w-[calc(100vw-24px)] rounded-2xl border border-[#C9A96E]/65 bg-[#FAF5EB] shadow-2xl flex flex-col overflow-hidden">
      <div className="bg-[#3D0F1C] px-4 py-3 text-amber-50 flex items-center justify-between border-b border-amber-400/30">
        <div className="flex items-center gap-2">
          <Bot className="w-4 h-4 text-amber-300" />
          <div>
            <div className="text-sm font-bold text-amber-100">Strands AI Copilot</div>
            <div className="text-[10px] text-amber-200/80">
              Live State v{currentVersion} · Delta-backed Rollback
            </div>
          </div>
        </div>
        <button
          type="button"
          onClick={onClose}
          className="p-1 rounded-lg hover:bg-white/10 text-amber-200"
        >
          <X className="w-4 h-4" />
        </button>
      </div>

      <div className="px-3 py-2 border-b border-amber-900/10 bg-[#F3E9D6]/70 flex flex-wrap gap-1.5">
        {QUICK_PROMPTS.map((q) => (
          <button
            key={q}
            type="button"
            disabled={sending}
            onClick={() => void sendMessage(q)}
            className="text-[10px] rounded-full border border-[#C9A96E]/60 bg-white hover:bg-amber-50 px-2.5 py-1 text-[#4A1221] font-medium text-left"
          >
            {q}
          </button>
        ))}
      </div>

      <div className="flex-1 overflow-y-auto p-3 space-y-2.5 text-xs">
        {messages.map((m, idx) => (
          <div
            key={idx}
            className={`rounded-xl px-3 py-2 whitespace-pre-wrap leading-relaxed ${
              m.role === "user"
                ? "ml-8 bg-[#4A1221] text-amber-50"
                : "mr-4 bg-white border border-stone-200 text-[#2D1E17]"
            }`}
          >
            <div>{m.content}</div>
            {m.role === "assistant" && (m.stateVersion || (m.actions && m.actions.length > 0)) && (
              <div className="mt-1.5 pt-1.5 border-t border-stone-100 flex flex-wrap items-center gap-1.5 text-[10px] text-stone-500">
                {m.stateVersion && (
                  <span className="inline-flex items-center gap-1 rounded bg-amber-50 px-1.5 py-0.5 text-[#4A1221] font-semibold">
                    <Sparkles className="w-2.5 h-2.5" /> v{m.stateVersion}
                  </span>
                )}
                {m.actions?.map((a, ai) => (
                  <span
                    key={ai}
                    className="inline-flex items-center gap-1 rounded bg-stone-100 px-1.5 py-0.5 font-mono"
                  >
                    <Terminal className="w-2.5 h-2.5" />
                    {String(a.tool ?? "tool")}
                  </span>
                ))}
              </div>
            )}
          </div>
        ))}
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
          placeholder="Tell the Strands agent what happened..."
          className="flex-1 rounded-xl border border-stone-300 px-3 py-2 text-xs focus:outline-none focus:border-[#4A1221]"
        />
        <button
          type="submit"
          disabled={sending || !input.trim()}
          className="rounded-xl bg-[#4A1221] hover:bg-[#61182C] disabled:opacity-50 text-amber-100 p-2"
        >
          <Send className="w-4 h-4" />
        </button>
      </form>
    </div>
  );
};
