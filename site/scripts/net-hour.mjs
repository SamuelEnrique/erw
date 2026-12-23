// session 30088: one hour of the hourly network file, for check-values.mjs. The file keeps each balancing authority's last 48
// hours, and its hourly refresh can drop the oldest between a page's read and the check's (05:06 UTC, 23 December 2026). Only
// an hour older than all the file holds is asked of the stored row; an hour missing inside the file's span stays missing.
// Session 30089: an hour newer than all the file holds is asked of `again`, the file read once more: the store's cache keeps a
// copy for 60 seconds, so for a minute after a refresh the page can hold the new file and the check the old one (06:06 UTC,
// 23 December 2026).
export async function netHour(recent, hour, stored, again) {
  const held = recent?.[hour];
  const hours = Object.keys(recent ?? {}).sort();
  if (held !== undefined || !hours.length) return held;
  if (hour < hours[0]) return stored(hour);
  if (hour > hours[hours.length - 1]) return (await again())?.[hour];
  return undefined;
}

/** The file read again after the cache's minute; one wait serves every figure asked within ten minutes of it. */
export function readAgain(read, wait, now = Date.now) {
  let doc = null, at = 0;
  return async () => {
    if (!doc || now() - at > 600_000) { await wait(); doc = await read(); at = now(); }
    return doc;
  };
}
