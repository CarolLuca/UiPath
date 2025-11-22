export function colLettersToIndex(col: string): number {
  let result = 0;
  for (const char of col) {
    result = result * 26 + (char.charCodeAt(0) - 64);
  }
  return result;
}

export function indexToColumn(index: number): string {
  let result = "";
  let idx = index;
  while (idx > 0) {
    const remainder = (idx - 1) % 26;
    result = String.fromCharCode(65 + remainder) + result;
    idx = Math.floor((idx - 1) / 26);
  }
  return result;
}

export function indexToColumnFlexible(value: string | number): number | string {
  if (typeof value === "number") return indexToColumn(value);
  return colLettersToIndex(value);
}
