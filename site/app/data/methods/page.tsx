// Energy Research Warehouse (ERW) site, chain 805 (session 12405): /data/methods, the methods index lib/release.ts and
// the reviewer list name (lib/reviewer.ts), which answered "No page at this address" until here (window 1 found it, 4
// December 2026). The index is the Data page's "Method notes, by tool" (lib/datasources.ts notesByTool): one list, not two.
import { redirect } from "next/navigation";

export default function MethodsIndex() {
  redirect("/data#methods");
}
