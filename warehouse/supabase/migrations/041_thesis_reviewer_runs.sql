-- Energy Research Warehouse (ERW), chain 805 (session 12401): Thesis Builder (/thesis, in review), a reviewer's runs.
--
-- Chain 800 builds a reviewer link (site/lib/reviewer.ts): a named reviewer, labelled reviewer-1 to reviewer-8 and never
-- by name, opens the pages Samuel lists, Thesis Builder among them, with a cap on the runs each may start (default
-- two). The page asks the database to count, so the cap holds whatever the browser does:
--
--   1. public.thesis_runs.requested_by (text, null on every run the internal view or a person started): the label of
--      the reviewer who started the run. No name, address or other identifier is stored.
--   2. public.thesis_submit_by(p_token, p_by, p_cap, p_niche, p_stage, p_geography): queues a reviewer's run. It counts
--      that label's runs that did not fail (a run that failed is not the reviewer's to pay for), refuses at the cap
--      ('cap'), and otherwise calls thesis_submit (migration 024: the internal token, the day's number of runs and the
--      dispatch of thesis.yml are that function's, unchanged), then writes the label on the new row. Two requests at
--      once from one label are taken one after the other (an advisory lock on the label), so the cap cannot be passed
--      by pressing twice.
--   3. public.thesis_used_by(p_token, p_by): how many of the cap that label has used, for the Run box.
--   4. public.thesis_run_by(p_token, p_run_id): which label started a run, so a reviewer reads only that label's runs.
--   5. public.thesis_list_by(p_token, p_by): the runs one label started, without their reports.
--
-- Until this is applied the page reads no count, and a reviewer's Run box says that starting a run is not open yet; the
-- internal view's runs go as before. Safe to run again.

alter table public.thesis_runs add column if not exists requested_by text;
alter table public.thesis_runs drop constraint if exists thesis_runs_requested_by_check;
alter table public.thesis_runs add constraint thesis_runs_requested_by_check check (requested_by is null or requested_by ~ '^reviewer-[0-9]{1,2}$');

create or replace function public.thesis_used_by(p_token text, p_by text)
returns integer language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.thesis_token_ok(p_token) then
    raise exception 'not authorized' using errcode = '42501';
  end if;
  if p_by is null or p_by !~ '^reviewer-[0-9]{1,2}$' then
    return 0;
  end if;
  return (select count(*) from public.thesis_runs where requested_by = p_by and status <> 'failed');
end;
$$;
revoke all on function public.thesis_used_by(text, text) from public;
grant execute on function public.thesis_used_by(text, text) to anon, authenticated;

-- 4. public.thesis_run_by(p_token, p_run_id): the label of the reviewer who started a run, or null. The page shows a
--    reviewer the runs that reviewer started and the showcase's, and no other (thesis_get of 024 is not changed).
create or replace function public.thesis_run_by(p_token text, p_run_id text)
returns text language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.thesis_token_ok(p_token) then
    raise exception 'not authorized' using errcode = '42501';
  end if;
  return (select requested_by from public.thesis_runs where run_id = p_run_id);
end;
$$;
revoke all on function public.thesis_run_by(text, text) from public;
grant execute on function public.thesis_run_by(text, text) to anon, authenticated;

-- 5. public.thesis_list_by(p_token, p_by): the runs one reviewer started, newest first, without their reports (the
--    columns of thesis_list), so a reviewer who leaves the page finds a run again.
create or replace function public.thesis_list_by(p_token text, p_by text)
returns jsonb language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.thesis_token_ok(p_token) then
    raise exception 'not authorized' using errcode = '42501';
  end if;
  if p_by is null or p_by !~ '^reviewer-[0-9]{1,2}$' then
    return '[]'::jsonb;
  end if;
  return coalesce((
    select jsonb_agg(jsonb_build_object('run_id', r.run_id, 'niche', r.niche, 'stage', r.stage, 'geography', r.geography,
                                        'status', r.status, 'note', r.note, 'requested_at', r.requested_at,
                                        'started_at', r.started_at, 'finished_at', r.finished_at) order by r.requested_at desc)
    from public.thesis_runs r where r.requested_by = p_by), '[]'::jsonb);
end;
$$;
revoke all on function public.thesis_list_by(text, text) from public;
grant execute on function public.thesis_list_by(text, text) to anon, authenticated;

create or replace function public.thesis_submit_by(p_token text, p_by text, p_cap integer, p_niche text, p_stage text, p_geography text)
returns jsonb language plpgsql volatile security definer set search_path = '' as $$
declare
  n integer;
  r jsonb;
begin
  if not public.thesis_token_ok(p_token) then
    raise exception 'not authorized' using errcode = '42501';
  end if;
  if p_by is null or p_by !~ '^reviewer-[0-9]{1,2}$' or p_cap is null or p_cap < 0 or p_cap > 20 then
    return jsonb_build_object('ok', false, 'reason', 'input');
  end if;
  perform pg_advisory_xact_lock(hashtext('thesis_submit_by:' || p_by));
  select count(*) into n from public.thesis_runs where requested_by = p_by and status <> 'failed';
  if n >= p_cap then
    return jsonb_build_object('ok', false, 'reason', 'cap', 'used', n);
  end if;
  r := public.thesis_submit(p_token, p_niche, p_stage, p_geography);
  if (r ->> 'ok') = 'true' then
    update public.thesis_runs set requested_by = p_by where run_id = r ->> 'run_id';
    return r || jsonb_build_object('used', n + 1);
  end if;
  return r || jsonb_build_object('used', n);
end;
$$;
revoke all on function public.thesis_submit_by(text, text, integer, text, text, text) from public;
grant execute on function public.thesis_submit_by(text, text, integer, text, text, text) to anon, authenticated;
