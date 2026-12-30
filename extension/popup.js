const inputEl = document.getElementById("input");
const statusEl = document.getElementById("status");

document.getElementById("cleanBtn").onclick = async () => {
  const { cleanedText, removed } = cleanAiText(inputEl.value);
  inputEl.value = cleanedText;
  if (cleanedText) {
    await navigator.clipboard.writeText(cleanedText);
  }
  statusEl.textContent = `Removed ${removed} artifact(s) and copied to clipboard.`;
};

document.getElementById("pageBtn").onclick = async () => {
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  if (!tab || !tab.id) return;
  await chrome.scripting.executeScript({
    target: { tabId: tab.id },
    func: () => {
      const el = document.activeElement;
      if (!el || (el.tagName !== "TEXTAREA" && el.tagName !== "INPUT")) return;
      el.value = el.value
        .replace(/[\u200b\u200c\u200d\ufeff\u2060]/g, "")
        .replace(/[“”]/g, '"')
        .replace(/[‘’]/g, "'")
        .replace(/\\([*_#`~\[\]()\-+.!>])/g, "$1")
        .replace(/\\+/g, "")
        .replace(/\*\*(.+?)\*\*/g, "$1")
        .replace(/\s*[—–]\s*|\s+--+\s+/g, ", ")
        .trim();
      el.dispatchEvent(new Event("input", { bubbles: true }));
    },
  });
  statusEl.textContent = "Cleaned the active text field on this page.";
};
