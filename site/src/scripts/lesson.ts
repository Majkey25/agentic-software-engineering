import { bindChecks } from './store';

bindChecks(document);

document.addEventListener('click', async (e) => {
  const button = (e.target as Element).closest<HTMLButtonElement>('button[data-copy]');
  if (!button) return;
  const { again, copied, failed } = document.querySelector<HTMLElement>('article')!
    .dataset as Record<string, string>;
  const text = [...button.closest('.prompt')!.querySelectorAll('p')]
    .map((p) => p.textContent)
    .join('\n\n');
  try {
    await navigator.clipboard.writeText(text);
    button.textContent = copied;
  } catch {
    button.textContent = failed;
  }
  setTimeout(() => (button.textContent = again), 1800);
});
