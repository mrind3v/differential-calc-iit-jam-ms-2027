import React, { useEffect, useRef } from 'react';
import { Keyboard, X } from 'lucide-react';

interface ShortcutsModalProps {
  open: boolean;
  onClose: () => void;
}

const GROUPS = [
  {
    title: 'Navigation',
    items: [
      { keys: ['N', '→'], label: 'Next question' },
      { keys: ['P', '←'], label: 'Previous question' },
    ],
  },
  {
    title: 'Answering',
    items: [
      { keys: ['A–D', '1–4'], label: 'Select MCQ / toggle MSQ option' },
      { keys: ['Enter'], label: 'Check / submit answer (Practice)' },
      { keys: ['X'], label: 'Clear current response' },
      { keys: ['V'], label: 'Toggle Virtual Calculator (NAT)' },
    ],
  },
  {
    title: 'Tools',
    items: [
      { keys: ['S'], label: 'Open / close Solution Drawer (Practice)' },
      { keys: ['F'], label: 'Flag / unflag question' },
      { keys: ['?'], label: 'Toggle this shortcuts guide' },
      { keys: ['Esc'], label: 'Close open drawer / modal' },
    ],
  },
] as const;

export const ShortcutsModal: React.FC<ShortcutsModalProps> = ({ open, onClose }) => {
  const dialogRef = useRef<HTMLDialogElement>(null);
  const sheetRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const dialog = dialogRef.current;
    if (!dialog) return;
    if (open && !dialog.open) {
      dialog.showModal();
    } else if (!open && dialog.open) {
      dialog.close();
    }
  }, [open]);

  const handleBackdropClick = (e: React.MouseEvent<HTMLDialogElement>) => {
    if (sheetRef.current && !sheetRef.current.contains(e.target as Node)) {
      onClose();
    }
  };

  return (
    <dialog
      ref={dialogRef}
      className="ShortcutsDialog"
      aria-labelledby="shortcuts-modal-title"
      onCancel={(e) => {
        e.preventDefault();
        onClose();
      }}
      onClick={handleBackdropClick}
    >
      <div ref={sheetRef} className="shortcuts-sheet">
        <div className="drawer-header">
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
            <Keyboard size={18} color="var(--brand)" aria-hidden="true" />
            <h2 id="shortcuts-modal-title" className="drawer-title">
              Keyboard Shortcuts
            </h2>
          </div>
          <button
            type="button"
            className="icon-btn"
            aria-label="Close keyboard shortcuts"
            autoFocus
            onClick={onClose}
          >
            <X size={18} />
          </button>
        </div>

        <div className="shortcuts-body">
          <div className="shortcuts-groups">
            {GROUPS.map((group) => (
              <section key={group.title} className="shortcuts-group">
                <h3 className="shortcuts-group-title">{group.title}</h3>
                <div className="shortcut-list">
                  {group.items.map((item) => (
                    <div key={item.label} className="shortcut-row">
                      <span className="shortcut-desc">{item.label}</span>
                      <span className="shortcut-keys">
                        {item.keys.map((k, idx) => (
                          <React.Fragment key={k}>
                            {idx > 0 && <span className="shortcut-or">/</span>}
                            <kbd className="kbd-key">{k}</kbd>
                          </React.Fragment>
                        ))}
                      </span>
                    </div>
                  ))}
                </div>
              </section>
            ))}
          </div>
          <p className="shortcuts-note">
            Single-key shortcuts pause automatically while you type in NAT, search, or Mistake Log note fields.
          </p>
        </div>
      </div>
    </dialog>
  );
};
