import type { EnvZone, Guest, PreferenceStrength, RsvpStatus } from "../types/wedding";

export function initials(name: string): string {
  const parts = name.trim().split(/\s+/).filter(Boolean);
  if (parts.length === 0) return "?";
  if (parts.length === 1) return parts[0].slice(0, 2).toUpperCase();
  return (parts[0][0] + parts[parts.length - 1][0]).toUpperCase();
}

export function envLabel(env: EnvZone): string {
  if (env === "draught") return "Draught";
  return "Warm";
}

export function rsvpLabel(status: RsvpStatus): string {
  if (status === "confirmed") return "Confirmed";
  if (status === "pending") return "Pending";
  return "Declined";
}

export function strengthLabel(strength: PreferenceStrength): string {
  if (strength === "strong") return "Strong";
  if (strength === "normal") return "Normal";
  return "None";
}

/** Deterministic tasteful jewel-tone badge color for a guest's family or social group */
const GROUP_PALETTE = [
  "#9B2C3E", // deep rose maroon
  "#B45309", // saffron amber
  "#0F766E", // peacock teal
  "#6D28D9", // royal plum
  "#1D4ED8", // sapphire
  "#BE185D", // rani pink
  "#047857", // emerald
  "#9333EA", // amethyst
  "#C2410C", // marigold burnt orange
  "#334155", // slate
];

export function guestGroupColor(guest: Guest): string {
  const key = guest.group || guest.guest_id;
  let hash = 0;
  for (let i = 0; i < key.length; i++) {
    hash = (hash * 31 + key.charCodeAt(i)) >>> 0;
  }
  return GROUP_PALETTE[hash % GROUP_PALETTE.length];
}
