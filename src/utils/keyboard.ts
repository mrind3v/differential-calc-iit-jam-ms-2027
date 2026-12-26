import type { OptionKey } from '../types/trainer';

const NON_TYPING_INPUT_TYPES = new Set(['radio', 'checkbox', 'button', 'submit', 'reset']);

/**
 * Returns true when focus is inside a text entry or editable control where
 * single-key shortcuts must not steal keystrokes.
 */
export function isTypingTarget(target: EventTarget | null): boolean {
  if (!(target instanceof HTMLElement)) return false;
  if (target.isContentEditable) return true;
  if (target instanceof HTMLTextAreaElement || target instanceof HTMLSelectElement) return true;
  if (target instanceof HTMLInputElement) {
    return !NON_TYPING_INPUT_TYPES.has((target.type || 'text').toLowerCase());
  }
  return false;
}

/**
 * Returns true when the target is an interactive element that natively handles
 * Enter (buttons, links, disclosure summaries).
 */
export function isButtonLike(target: EventTarget | null): boolean {
  if (!(target instanceof HTMLElement)) return false;
  return target.closest('button, a[href], summary, [role="button"]') !== null;
}

/**
 * Maps A–D or 1–4 keys to question OptionKey values.
 */
export function mapOptionKey(key: string): OptionKey | null {
  switch (key.toLowerCase()) {
    case 'a':
    case '1':
      return 'A';
    case 'b':
    case '2':
      return 'B';
    case 'c':
    case '3':
      return 'C';
    case 'd':
    case '4':
      return 'D';
    default:
      return null;
  }
}
