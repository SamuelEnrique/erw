// session 30088: one hour of the hourly network file, for check-values.mjs. The file keeps each balancing authority's last 48
// hours, and its hourly refresh can drop the oldest between a page's read and the check's (05:06 UTC, 23 December 2026). Only
// an hour older than all the file holds is asked of the stored row; an hour missing inside the file's span stays missing.
export async function netHour(recent, hour, stored) {
  const held = recent?.[hour];
  const oldest = Object.keys(recent ?? {}).sort()[0];
  if (held !== undefined || !oldest || hour >= oldest) return held;
  return stored(hour);
}
