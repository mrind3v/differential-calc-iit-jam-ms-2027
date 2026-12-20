import type { UnitDataset } from '../../types/trainer';
import differentialCalculusRaw from './differential-calculus.json';

/**
 * Multi-unit registry.
 * To add a new IIT JAM MS unit (e.g., Linear Algebra, Sequence & Series):
 *   1. Drop its JSON file matching `UnitDataset` into `src/data/units/`.
 *   2. Import it here and append it to `UNITS`.
 */
export const UNITS: UnitDataset[] = [
  differentialCalculusRaw as unknown as UnitDataset,
];

export function getUnitById(id: string): UnitDataset {
  return UNITS.find((u) => u.id === id) ?? UNITS[0];
}
