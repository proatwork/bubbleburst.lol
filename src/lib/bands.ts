export type BandId = 'calm' | 'inflating' | 'stretched' | 'critical' | 'burst';

export interface Band {
  id: BandId;
  label: string;
  min: number;
  max: number;
  /** One line a first-time visitor can read to understand the band. */
  meaning: string;
  /**
   * The answer to "is a financial crisis coming?" shown in the hero, fixed per band: a short lead, then a line whose last word
   * is set in the band's colour, e.g. "Not yet." / "It's" / "stretched.".
   */
  answer: { lead: string; verb: string; word: string };
}

export type Direction = 'up' | 'down' | 'flat';

export interface Delta {
  value: number;
  direction: Direction;
}

export const PRESSURE_MIN = 0;
export const PRESSURE_MAX = 100;

export const BANDS: readonly Band[] = [
  { id: 'calm', label: 'Calm', min: 0, max: 24, meaning: 'Debt, funding and markets look normal.', answer: { lead: 'No.', verb: "It's", word: 'calm.' } },
  { id: 'inflating', label: 'Inflating', min: 25, max: 49, meaning: 'Debt or asset prices are building up faster than incomes.', answer: { lead: 'Not soon.', verb: "It's", word: 'inflating.' } },
  { id: 'stretched', label: 'Stretched', min: 50, max: 74, meaning: 'Most classic crisis warnings are flashing. Timing is the open question.', answer: { lead: 'Not yet.', verb: "It's", word: 'stretched.' } },
  { id: 'critical', label: 'Critical', min: 75, max: 99, meaning: 'Stress is visible in markets or banks. One trigger could do it.', answer: { lead: 'It could.', verb: "It's", word: 'critical.' } },
  { id: 'burst', label: 'Burst', min: 100, max: 100, meaning: 'A financial crisis is under way.', answer: { lead: 'Yes.', verb: "It's", word: 'here.' } },
];

export function bandFor(pressure: number): Band {
  if (!Number.isInteger(pressure) || pressure < PRESSURE_MIN || pressure > PRESSURE_MAX) {
    throw new RangeError(`pressure must be an integer between ${PRESSURE_MIN} and ${PRESSURE_MAX}, got ${pressure}`);
  }
  const band = BANDS.find((b) => pressure >= b.min && pressure <= b.max);
  if (!band) throw new RangeError(`no band covers pressure ${pressure}`);
  return band;
}

export function deltaFor(pressure: number, previous: number | undefined): Delta | null {
  if (previous === undefined) return null;
  const value = pressure - previous;
  const direction: Direction = value > 0 ? 'up' : value < 0 ? 'down' : 'flat';
  return { value, direction };
}
