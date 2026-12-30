/** Remember a value in this browser. Reading still works when storage is blocked. */
export function save(key: string, value: string) {
  try {
    localStorage.setItem(`ase:${key}`, value);
  } catch {
    /* Private windows may refuse storage. */
  }
}

export function recall(key: string): string | null {
  try {
    return localStorage.getItem(`ase:${key}`);
  } catch {
    return null;
  }
}

/** Keep every copy of a checkbox, in the book and in the text, in step. */
export function bindChecks(root: ParentNode) {
  for (const box of root.querySelectorAll<HTMLInputElement>('[data-check]')) {
    const key = `check:${box.dataset.check}`;
    box.checked = recall(key) === '1';
    box.addEventListener('change', () => save(key, box.checked ? '1' : '0'));
  }
}
