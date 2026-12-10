-- Home Food · Supabase schema v1
-- One household with two accounts. Shared: the weekly plan and shopping checks. Private: favorites, intake, Health/Oura data.
-- The recipe library stays in the app itself (81 recipes, built from recipes/*.json); the database stores only what the two of you change.

-- ---------- household ----------
create table public.households (
  id uuid primary key default gen_random_uuid(),
  name text not null default 'Home',
  join_code text not null unique default upper(substr(md5(random()::text), 1, 6)),
  created_at timestamptz not null default now()
);

create table public.members (
  household_id uuid not null references public.households(id) on delete cascade,
  user_id uuid not null references auth.users(id) on delete cascade,
  display_name text not null default '',
  lang text not null default 'zh' check (lang in ('zh', 'en')),
  joined_at timestamptz not null default now(),
  primary key (household_id, user_id),
  unique (user_id)                       -- each account belongs to one household
);

-- true when the signed-in user belongs to this household (security definer avoids recursive policies)
create or replace function public.is_member(h uuid) returns boolean
language sql stable security definer set search_path = public as $$
  select exists (select 1 from public.members where household_id = h and user_id = auth.uid());
$$;

create or replace function public.my_household() returns uuid
language sql stable security definer set search_path = public as $$
  select household_id from public.members where user_id = auth.uid();
$$;

-- first person creates the household; the second joins with its 6-letter code
create or replace function public.create_household(p_name text, p_display text) returns uuid
language plpgsql security definer set search_path = public as $$
declare h uuid;
begin
  if public.my_household() is not null then raise exception 'already in a household'; end if;
  insert into public.households(name) values (coalesce(nullif(p_name, ''), 'Home')) returning id into h;
  insert into public.members(household_id, user_id, display_name) values (h, auth.uid(), coalesce(p_display, ''));
  return h;
end $$;

create or replace function public.join_household(p_code text, p_display text) returns uuid
language plpgsql security definer set search_path = public as $$
declare h uuid;
begin
  if public.my_household() is not null then raise exception 'already in a household'; end if;
  select id into h from public.households where join_code = upper(trim(p_code));
  if h is null then raise exception 'code not found'; end if;
  if (select count(*) from public.members where household_id = h) >= 2 then raise exception 'household is full'; end if;
  insert into public.members(household_id, user_id, display_name) values (h, auth.uid(), coalesce(p_display, ''));
  return h;
end $$;

-- ---------- shared: weekly plan ----------
create table public.plan_entries (
  id uuid primary key default gen_random_uuid(),
  household_id uuid not null references public.households(id) on delete cascade,
  week_start date not null,                         -- Monday of that week
  day smallint not null check (day between 0 and 6),
  recipe_id text not null,
  ver text not null default 'orig' check (ver in ('orig', 'light')),
  servings smallint not null default 2 check (servings between 1 and 12),
  created_by uuid references auth.users(id) default auth.uid(),
  updated_at timestamptz not null default now()
);
create index on public.plan_entries (household_id, week_start);

-- ---------- shared: shopping list ticks ----------
create table public.shopping_checks (
  household_id uuid not null references public.households(id) on delete cascade,
  week_start date not null,
  item_key text not null,                           -- ingredient key, e.g. 'garlic'
  checked_by uuid references auth.users(id) default auth.uid(),
  checked_at timestamptz not null default now(),
  primary key (household_id, week_start, item_key)
);

-- ---------- private: favorites ----------
create table public.favorites (
  user_id uuid not null references auth.users(id) on delete cascade default auth.uid(),
  recipe_id text not null,
  created_at timestamptz not null default now(),
  primary key (user_id, recipe_id)
);

-- ---------- private: what I actually ate ----------
create table public.intake_logs (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references auth.users(id) on delete cascade default auth.uid(),
  eaten_on date not null,
  meal text not null default 'dinner' check (meal in ('breakfast', 'lunch', 'dinner', 'snack')),
  recipe_id text,                                   -- null for something not in the cookbook
  ver text check (ver in ('orig', 'light')),
  portion numeric not null default 1,               -- 1 = one person's portion
  label text,                                       -- free text when recipe_id is null
  kcal int, protein_g int, carbs_g int, fat_g int,
  created_at timestamptz not null default now()
);
create index on public.intake_logs (user_id, eaten_on);

-- ---------- private: daily Apple Health + Oura numbers ----------
create table public.health_daily (
  user_id uuid not null references auth.users(id) on delete cascade,
  day date not null,
  source text not null check (source in ('apple', 'oura')),
  steps int, active_kcal int, resting_hr int, weight_kg numeric,
  sleep_score int, readiness int, hrv_ms int,
  raw jsonb,
  updated_at timestamptz not null default now(),
  primary key (user_id, day, source)
);

-- secrets the server functions use; no policy, so the app itself can never read them
create table public.ingest_tokens (            -- for the daily iOS Shortcut upload
  user_id uuid primary key references auth.users(id) on delete cascade,
  token_hash text not null unique,
  created_at timestamptz not null default now()
);
create table public.oura_tokens (
  user_id uuid primary key references auth.users(id) on delete cascade,
  access_token text not null, refresh_token text not null, expires_at timestamptz not null
);

-- ---------- row level security ----------
alter table public.households enable row level security;
alter table public.members enable row level security;
alter table public.plan_entries enable row level security;
alter table public.shopping_checks enable row level security;
alter table public.favorites enable row level security;
alter table public.intake_logs enable row level security;
alter table public.health_daily enable row level security;
alter table public.ingest_tokens enable row level security;
alter table public.oura_tokens enable row level security;

create policy "see my household" on public.households for select using (public.is_member(id));
create policy "rename my household" on public.households for update using (public.is_member(id));
create policy "see my housemates" on public.members for select using (public.is_member(household_id));
create policy "edit my own member row" on public.members for update using (user_id = auth.uid());

create policy "shared plan" on public.plan_entries for all
  using (public.is_member(household_id)) with check (public.is_member(household_id));
create policy "shared checks" on public.shopping_checks for all
  using (public.is_member(household_id)) with check (public.is_member(household_id));

create policy "my favorites" on public.favorites for all using (user_id = auth.uid()) with check (user_id = auth.uid());
create policy "my intake" on public.intake_logs for all using (user_id = auth.uid()) with check (user_id = auth.uid());
create policy "my health" on public.health_daily for select using (user_id = auth.uid());
-- health_daily rows are written only by the server functions (service role), so no insert policy for users.

-- ---------- live updates for the shared parts ----------
alter publication supabase_realtime add table public.plan_entries, public.shopping_checks;

-- ---------- keep-alive: a tiny call a daily job can make so the free project isn't paused ----------
create or replace function public.ping() returns timestamptz language sql stable as $$ select now() $$;
grant execute on function public.ping() to anon, authenticated;

-- ---------- tighten what the app may change ----------
revoke update on public.members from authenticated, anon;
grant update (display_name, lang) on public.members to authenticated;          -- can't move yourself into another household
revoke update on public.households from authenticated, anon;
grant update (name) on public.households to authenticated;
revoke execute on function public.create_household(text, text), public.join_household(text, text), public.is_member(uuid), public.my_household() from public, anon;
grant execute on function public.create_household(text, text), public.join_household(text, text), public.is_member(uuid), public.my_household() to authenticated;

-- ---------- 2026-11-18: favorites and food log are visible to both of you; each edits only their own ----------
-- (applied as migrations home_food_v1_hardening + share_favorites_and_intake: helpers moved to schema "private",
--  private.same_household(other) added, favorites/intake_logs policies split into select (household) and write (self).)
