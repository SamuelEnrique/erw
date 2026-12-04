-- Energy Research Warehouse (ERW), migration 042 (chain 805, session 12406): the page's day of Thesis runs counts the
-- page's runs only.
--
-- thesis_submit (migration 024) refused a run once six rows of thesis_runs were requested in the UTC day, whatever made
-- them. A run kept by hand on a machine (warehouse/thesis/run.py --store: the showcase's reports, a session's checks)
-- is a row too, so on 4 December 2026 sixteen such runs used up the page's day before any reviewer ran one: the page
-- answered "Today's runs are used up." at about 10:54 UTC (seen on a local build, chain 805).
--
-- Such a row is inserted already running, requested_at and started_at both the now() of its one insert; a row this
-- function inserts is queued, and its runner sets started_at later. The count now leaves out the rows whose two times
-- are equal. Nothing else changes: the token, the field limits, the cap of six (p_per_day), the dispatch.
-- Applied by a person or window 1 (warehouse/supabase/apply.py or the SQL editor); safe to run twice.

create or replace function public.thesis_submit(p_token text, p_niche text, p_stage text, p_geography text, p_per_day integer default 6)
returns jsonb language plpgsql volatile security definer set search_path = '' as $$
declare
  niche text := btrim(regexp_replace(coalesce(p_niche, ''), '\s+', ' ', 'g'));
  stage text := btrim(regexp_replace(coalesce(p_stage, ''), '\s+', ' ', 'g'));
  geo   text := btrim(regexp_replace(coalesce(p_geography, ''), '\s+', ' ', 'g'));
  today date := (now() at time zone 'utc')::date;
  n     integer;
  id    text;
  sent  boolean := false;
begin
  if not public.thesis_token_ok(p_token) then
    raise exception 'not authorized' using errcode = '42501';
  end if;
  if length(niche) < 8 or length(niche) > 400 or length(stage) > 80 or length(geo) > 80 then
    return jsonb_build_object('ok', false, 'reason', 'input');
  end if;
  -- migration 042: a run the runner stores by hand (run.py --store) is inserted already running, its requested_at and
  -- started_at the one now() of its insert; it never came through this function and does not use the page's day
  select count(*) into n from public.thesis_runs
   where (requested_at at time zone 'utc')::date = today and started_at is distinct from requested_at;
  if n >= greatest(1, least(coalesce(p_per_day, 6), 24)) then
    return jsonb_build_object('ok', false, 'reason', 'day', 'runs_today', n);
  end if;
  id := to_char(now() at time zone 'utc', 'YYYYMMDD"T"HH24MISS"Z"') || '-' || substr(md5(random()::text || clock_timestamp()::text), 1, 6);
  insert into public.thesis_runs (run_id, niche, stage, geography) values (id, niche, stage, geo);
  begin
    perform public.erw_dispatch('thesis.yml', jsonb_build_object('ref', 'main', 'inputs', jsonb_build_object('run_id', id)));
    sent := true;
  exception when others then
    sent := false;      -- the run stays queued; the workflow's own schedule or a person's dispatch picks it up
  end;
  return jsonb_build_object('ok', true, 'run_id', id, 'dispatched', sent);
end;
$$;
revoke all on function public.thesis_submit(text, text, text, text, integer) from public;
grant execute on function public.thesis_submit(text, text, text, text, integer) to anon, authenticated;
