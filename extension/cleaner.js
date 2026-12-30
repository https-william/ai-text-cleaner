/**
 * Browser-side AI Text Cleaner engine (mirrors cleaner.py).
 */
function cleanAiText(text) {
  if (!text) return { cleanedText: "", removed: 0 };
  let out = text;
  let removed = 0;

  const countAndSub = (regex, replacement) => {
    const matches = out.match(regex);
    if (matches) removed += matches.length;
    out = out.replace(regex, replacement);
  };

  countAndSub(/[\u200b\u200c\u200d\ufeff\u2060]/g, "");
  countAndSub(/[\u00a0\u202f]/g, " ");
  countAndSub(/[“”]/g, '"');
  countAndSub(/[‘’]/g, "'");
  countAndSub(/^\s*(?:[-*_]\s*){3,}$/gm, "");
  countAndSub(/\\([*_#`~\[\]()\-+.!>])/g, "$1");
  countAndSub(/\\+/g, "");
  countAndSub(/^\s{0,3}#{1,6}\s+/gm, "");
  countAndSub(/\*\*\*(.+?)\*\*\*/g, "$1");
  countAndSub(/\*\*(.+?)\*\*|__(.+?)__/g, (_, a, b) => a || b || "");
  countAndSub(/`([^`]+)`/g, "$1");
  countAndSub(/\s*[—–]\s*|\s+--+\s+/g, ", ");

  out = out
    .replace(/,\s*,+/g, ", ")
    .replace(/\s+([,.;:!?])/g, "$1")
    .replace(/[ \t]{2,}/g, " ")
    .replace(/\n{3,}/g, "\n\n")
    .split("\n")
    .map((line) => line.trim())
    .join("\n")
    .trim();

  return { cleanedText: out, removed };
}
