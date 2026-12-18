-- Energy Research Warehouse (ERW): the rollback of migration 043 (chain 900, session 21037). It lives in rollbacks/, not
-- in migrations/, so that apply.py's full run and its --only never pick it up; it is applied by name, by a person:
--
--     python warehouse/supabase/apply.py --rollback 043
--
-- It puts back migration 024's thesis_list, which counts report -> landscape -> companies. No row is deleted, and no
-- function or table is dropped. Safe to run again.

create or replace function public.thesis_list(p_token text)
returns jsonb language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.thesis_token_ok(p_token) then
    raise exception 'not authorized' using errcode = '42501';
  end if;
  return coalesce((
    select jsonb_agg(r order by r.requested_at desc)
    from (
      select run_id, niche, stage, geography, status, note, requested_at, started_at, finished_at,
             coalesce(jsonb_array_length(report -> 'landscape' -> 'companies'), 0) as companies,
             case when pitchbook is not null then 'received' when pitchbook_request is not null then 'pending' else 'none' end as pitchbook
      from public.thesis_runs order by requested_at desc limit 200
    ) r), '[]'::jsonb);
end;
$$;
revoke all on function public.thesis_list(text) from public;
grant execute on function public.thesis_list(text) to anon, authenticated;
