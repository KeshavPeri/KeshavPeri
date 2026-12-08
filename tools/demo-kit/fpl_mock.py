"""Sample data and a tiny PostgREST stand-in so FPL Advisor can be filmed
without its real database (which holds real people's names).

All names of mini-league rivals are invented. Footballers are public figures.
"""
import json, random, re
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import urlparse, parse_qsl

random.seed(15)
LEAGUE_ID = 848654
NEXT_GW = 15
ME = 4417001

TEAMS = ['ARS', 'AVL', 'BOU', 'BRE', 'BHA', 'CHE', 'COV', 'CRY', 'EVE', 'FUL', 'HUL', 'IPS', 'LEE', 'LIV', 'MCI', 'MUN', 'NEW', 'NFO', 'SUN', 'TOT']
teams = [{'id': i + 1, 'short_name': t, 'name': t} for i, t in enumerate(TEAMS)]
TID = {t['short_name']: t['id'] for t in teams}

# id, web_name, team, position (1 GK, 2 DEF, 3 MID, 4 FWD), price in tenths
P = [
    (1, 'Raya', 'ARS', 1, 58), (2, 'Pickford', 'EVE', 1, 52),
    (3, 'Gabriel', 'ARS', 2, 64), (4, 'Van Dijk', 'LIV', 2, 61), (5, 'Gvardiol', 'MCI', 2, 60),
    (6, 'Muñoz', 'CRY', 2, 56), (7, 'Robinson', 'FUL', 2, 48),
    (8, 'M.Salah', 'LIV', 3, 136), (9, 'Saka', 'ARS', 3, 104), (10, 'Palmer', 'CHE', 3, 107),
    (11, 'Mbeumo', 'MUN', 3, 82), (12, 'Gordon', 'NEW', 3, 76),
    (13, 'Haaland', 'MCI', 4, 148), (14, 'Isak', 'LIV', 4, 106), (15, 'Watkins', 'AVL', 4, 87),
    (16, 'João Pedro', 'CHE', 4, 79), (17, 'Semenyo', 'BOU', 3, 74), (18, 'Wood', 'NFO', 4, 72),
    (19, 'Rice', 'ARS', 3, 68), (20, 'Saliba', 'ARS', 2, 61),
]
players = [{'id': i, 'code': 100000 + i, 'web_name': n, 'team_id': TID[t], 'element_type': pos, 'now_cost': c,
            'status': 'a', 'chance_of_playing_next_round': None} for i, n, t, pos, c in P]
players[11]['status'] = 'd'
players[11]['chance_of_playing_next_round'] = 75

base = datetime(2026, 8, 22, 10, 30, tzinfo=timezone.utc)
gameweeks = []
for gw in range(1, 39):
    dl = base + timedelta(days=7 * (gw - 1))
    if gw == 15:
        dl = datetime(2026, 12, 12, 13, 30, tzinfo=timezone.utc)
    gameweeks.append({'id': gw, 'name': f'Gameweek {gw}', 'deadline_time': dl.isoformat().replace('+00:00', 'Z'),
                      'is_next': gw == NEXT_GW, 'finished': gw < NEXT_GW})

XI = [1, 3, 4, 5, 8, 9, 10, 11, 12, 13, 14]
BENCH = [2, 6, 7, 15]
squads = [{'gameweek_id': NEXT_GW, 'bank': 7, 'squad_value': 1023, 'free_transfers': 1, 'source': 'api_sync',
           'chips_used': [{'name': 'wildcard', 'event': 6, 'time': '2026-09-26T09:00:00Z'}]}]
squad_picks = []
for pos, pid in enumerate(XI + BENCH, start=1):
    squad_picks.append({'gameweek_id': NEXT_GW, 'squad_position': pos, 'player_id': pid, 'is_starting': pid in XI,
                        'bench_order': (BENCH.index(pid) if pid in BENCH else None) if pid in BENCH else None,
                        'is_captain': pid == 13, 'is_vice_captain': pid == 8})
for sp in squad_picks:
    if sp['player_id'] in BENCH:
        sp['bench_order'] = BENCH.index(sp['player_id']) + 1

RUN = 77
solver_runs = [{'id': RUN, 'gameweek_id': NEXT_GW, 'horizon': 5, 'created_at': '2026-12-10T02:10:00Z'}]
EXP = {1: 4.1, 3: 4.9, 4: 4.6, 5: 4.4, 8: 7.3, 9: 6.2, 10: 6.0, 11: 5.1, 12: 4.3, 13: 8.6, 14: 5.8, 16: 5.7, 15: 3.9, 17: 4.8}
plans = [
    dict(plan_index=0, is_roll=False, transfer_in_player_id=16, transfer_out_player_id=15, captain_player_id=13,
         vice_captain_player_id=8, hit_cost=0, gross_points_rounded=62, net_points_rounded=62, confidence_band='clear'),
    dict(plan_index=1, is_roll=True, transfer_in_player_id=None, transfer_out_player_id=None, captain_player_id=13,
         vice_captain_player_id=8, hit_cost=0, gross_points_rounded=59, net_points_rounded=59, confidence_band='marginal'),
    dict(plan_index=2, is_roll=False, transfer_in_player_id=17, transfer_out_player_id=12, captain_player_id=13,
         vice_captain_player_id=8, hit_cost=0, gross_points_rounded=58, net_points_rounded=58, confidence_band='coin-flip'),
]
recommendations = []
solver_picks = []
LINEUPS = {0: [1, 3, 4, 5, 8, 9, 10, 11, 12, 13, 16], 1: XI, 2: [1, 3, 4, 5, 8, 9, 10, 11, 17, 13, 14]}
for pl in plans:
    lineup = LINEUPS[pl['plan_index']]
    recommendations.append({**pl, 'gameweek_id': NEXT_GW, 'coverage': None, 'solution_index': pl['plan_index'],
                            'solver_run_id': RUN, 'created_at': '2026-12-10T02:12:00Z', 'updated_at': '2026-12-10T02:12:00Z'})
    for pid in lineup:
        solver_picks.append({'run_id': RUN, 'gameweek_id': NEXT_GW, 'solution_index': pl['plan_index'], 'player_id': pid,
                             'expected_points': EXP.get(pid, 4.0), 'is_captain': pid == 13, 'is_lineup': True})

REASONS = {
    0: ["João Pedro for Watkins: better fixtures, and he takes the penalties.",
        "Watkins has Arsenal and Liverpool away in the next three; João Pedro has two home games and has started every match since Gameweek 9.",
        "Haaland is 2.1 projected points clear of the next-best captain, so captaincy is not close.",
        "Rolling the transfer instead is worth about 3 points less over the next five gameweeks."],
    1: ["Keeps two free transfers for Gameweek 16, when three of your players have double fixtures.",
        "Gives up about 3 projected points this week."],
    2: ["Gordon is a doubt (75% chance of playing); Semenyo is fit and on set pieces.",
        "Close to Plan A over five weeks, but less certain."],
}
recommendation_reasons = [{'gameweek_id': NEXT_GW, 'plan_index': p, 'order_index': i, 'reason': r}
                          for p, rs in REASONS.items() for i, r in enumerate(rs)]


def pts(app, g, a, cs, b, dc=0.0):
    d = {'appearance': app, 'goals': g, 'assists': a, 'clean_sheet': cs, 'bonus': b}
    if dc:
        d['defensive_contribution'] = dc
    return d


COMP = {16: pts(1.9, 2.1, 0.8, 0.0, 0.9), 15: pts(1.8, 1.2, 0.5, 0.0, 0.4), 13: pts(1.9, 4.3, 0.9, 0.0, 1.5),
        8: pts(1.9, 2.6, 1.6, 0.3, 0.9), 17: pts(1.8, 1.6, 0.8, 0.1, 0.5), 12: pts(1.4, 1.2, 0.9, 0.2, 0.6)}
DRIVERS = {
    16: [('xGI per 90, last 6', 0.71, 1.6), ('Home fixture', 1, 0.9), ('Penalty taker', 1, 0.7), ('Opponent xGA', 1.62, 0.5)],
    15: [('Away fixture', 1, -0.8), ('Opponent xGA', 0.88, -0.6), ('xGI per 90, last 6', 0.52, 0.9)],
    13: [('xGI per 90, last 6', 1.12, 2.8), ('Penalty taker', 1, 0.8), ('Home fixture', 1, 0.9)],
    8: [('xGI per 90, last 6', 0.94, 2.0), ('Penalty taker', 1, 0.8), ('Opponent xGA', 1.21, 0.4)],
    17: [('Set-piece taker', 1, 0.6), ('xGI per 90, last 6', 0.55, 1.0)],
    12: [('Fitness doubt', 0.75, -1.1), ('xGI per 90, last 6', 0.49, 0.8)],
}
player_projections = []
for pid, comp in COMP.items():
    player_projections.append({'gameweek_id': NEXT_GW, 'player_id': pid, 'model_version': 'baseline-v1', 'components': {'points': comp},
                               'computed_at': '2026-12-10T01:40:00Z', 'expected_points': round(sum(comp.values()), 1)})
    player_projections.append({'gameweek_id': NEXT_GW, 'player_id': pid, 'model_version': 'gbm-v1',
                               'components': {'drivers': [{'feature': f, 'value': v, 'contribution': c} for f, v, c in DRIVERS[pid]]},
                               'computed_at': '2026-12-10T01:45:00Z', 'expected_points': EXP.get(pid, 4.0)})

prediction_log = []
for gw in range(1, NEXT_GW):
    for pid in range(1, 21):
        proj = round(random.uniform(2.0, 8.5), 2)
        act = max(0, round(proj + random.gauss(0, 2.4)))
        for mv, noise in (('gbm-v1', 0.0), ('baseline-v1', 0.6)):
            pp = round(max(0.5, proj + random.gauss(0, noise)), 2)
            prediction_log.append({'gameweek_id': gw, 'player_id': pid, 'model_version': mv, 'projected_points': pp,
                                   'projected_minutes': 80, 'captured_at': gameweeks[gw - 1]['deadline_time'],
                                   'actual_points': act, 'actual_minutes': 90, 'settled_at': gameweeks[gw]['deadline_time'],
                                   'error': round(act - pp, 2)})

LEAGUE = [  # invented managers
    (4417005, 'Kante Stop Me Now', 'Arjun Mehta', 742, 61), (ME, 'Shiv KoteshwaRaya', 'Keshav Peri', 736, 72),
    (4417002, 'Saka Potatoes', 'Rohan Iyer', 731, 58), (4417003, 'Haaland Oates', 'Neha Kapoor', 719, 49),
    (4417004, 'Expected Toulouse', 'Vikram Rao', 704, 66), (4417006, 'Murder on Zidane Floor', 'Priya Nair', 698, 54),
    (4417007, 'Nkunku Fu Panda', 'Aditya Shah', 683, 41), (4417008, 'Yer Mané a Wizard', 'Kabir Singh', 671, 57),
]
mini_league_standings = []
for rank, (eid, team, name, total, ev) in enumerate(LEAGUE, start=1):
    mini_league_standings.append({'league_id': LEAGUE_ID, 'gameweek_id': NEXT_GW - 1, 'entry_id': eid, 'entry_name': team,
                                  'player_name': name, 'rank': rank, 'last_rank': rank + (1 if eid == ME else 0) - (1 if rank == 3 else 0),
                                  'total': total, 'event_total': ev, 'fetched_at': '2026-12-09T08:00:00Z'})

chip_advisories = [
    {'id': 901, 'gameweek_id': NEXT_GW, 'chip_code': 'BB', 'chip_gameweek_id': 19, 'delta': 14.2, 'solution_index': 0, 'solver_run_id': RUN},
    {'id': 902, 'gameweek_id': NEXT_GW, 'chip_code': 'TC', 'chip_gameweek_id': 19, 'delta': 9.1, 'solution_index': 0, 'solver_run_id': RUN},
]
chip_rebuild_picks = []

decisions = []
for gw, kind, cap, tin, tout in [(14, 'commit', 13, 9, 19), (13, 'override', 8, None, None), (12, 'commit', 13, 4, 20), (11, 'commit', 13, 11, 17)]:
    decisions.append({'gameweek_id': gw, 'plan_index': 0, 'kind': kind, 'decided_at': gameweeks[gw - 1]['deadline_time'],
                      'snapshot': {'is_roll': tin is None, 'transfer_in_player_id': tin, 'transfer_out_player_id': tout,
                                   'captain_player_id': cap, 'vice_captain_player_id': 13 if cap == 8 else 8,
                                   'hit_cost': 0, 'net_points_rounded': 55 + gw % 7, 'confidence_band': 'clear'}})

job_runs = [{'job_name': 'sync-squad', 'status': 'success', 'message': 'Squad synced', 'details': None,
             'started_at': '2026-12-10T01:00:00Z', 'finished_at': '2026-12-10T01:00:20Z'}]

TABLES = {
    'teams': teams, 'players': players, 'gameweeks': gameweeks, 'squads': squads, 'squad_picks': squad_picks,
    'solver_runs': solver_runs, 'solver_picks': solver_picks, 'recommendations': recommendations,
    'recommendation_reasons': recommendation_reasons, 'player_projections': player_projections,
    'prediction_log': prediction_log, 'mini_league_standings': mini_league_standings, 'chip_advisories': chip_advisories,
    'chip_rebuild_picks': chip_rebuild_picks, 'recommendation_decisions': decisions, 'job_runs': job_runs,
}
EMBED = {('recommendations', 'gameweeks'): ('gameweek_id', 'gameweeks'), ('players', 'teams'): ('team_id', 'teams')}


def _val(v):
    if v == 'null':
        return None
    if v in ('true', 'false'):
        return v == 'true'
    try:
        return float(v) if '.' in v else int(v)
    except ValueError:
        return v


def _match(row, col, expr):
    neg = expr.startswith('not.')
    if neg:
        expr = expr[4:]
    op, _, arg = expr.partition('.')
    v = row.get(col)
    if op == 'eq':
        ok = str(v).lower() == str(_val(arg)).lower() if not isinstance(v, bool) else v == _val(arg)
    elif op == 'neq':
        ok = v != _val(arg)
    elif op == 'in':
        items = [_val(x.strip('"')) for x in arg.strip('()').split(',') if x]
        ok = v in items or str(v) in [str(i) for i in items]
    elif op == 'is':
        ok = (v is None) if arg == 'null' else (v == _val(arg))
    elif op in ('gt', 'gte', 'lt', 'lte'):
        a = _val(arg)
        if v is None:
            ok = False
        else:
            ok = {'gt': v > a, 'gte': v >= a, 'lt': v < a, 'lte': v <= a}[op]
    else:
        ok = True
    return not ok if neg else ok


def _select(table, row, sel):
    if not sel or sel == '*':
        return dict(row)
    out = {}
    for part in re.findall(r'[\w]+\([^)]*\)|[\w]+', sel):
        m = re.match(r'(\w+)\(([^)]*)\)', part)
        if m:
            rel, cols = m.groups()
            fk, target = EMBED.get((table, rel), (None, rel))
            hit = next((r for r in TABLES.get(target, []) if fk and r.get('id') == row.get(fk)), None)
            out[rel] = {c.strip(): hit.get(c.strip()) for c in cols.split(',')} if hit else None
        else:
            out[part] = row.get(part)
    return out


def handle(url, method, headers):
    u = urlparse(url)
    table = u.path.rsplit('/', 1)[-1]
    if method != 'GET':
        return 201, '[]'
    rows = list(TABLES.get(table, []))
    q = parse_qsl(u.query, keep_blank_values=True)
    sel, order, limit = '*', None, None
    for k, v in q:
        if k == 'select':
            sel = v
        elif k == 'order':
            order = v
        elif k == 'limit':
            limit = int(v)
        elif k in ('offset',):
            pass
        else:
            rows = [r for r in rows if _match(r, k, v)]
    if order:
        for part in reversed(order.split(',')):
            col, *mods = part.split('.')
            rows.sort(key=lambda r: (r.get(col) is None, r.get(col) if r.get(col) is not None else 0), reverse='desc' in mods)
    if limit is not None:
        rows = rows[:limit]
    out = [_select(table, r, sel) for r in rows]
    if 'vnd.pgrst.object' in headers.get('accept', ''):
        if len(out) != 1:
            return 406, json.dumps({'code': 'PGRST116', 'details': f'The result contains {len(out)} rows', 'hint': None,
                                    'message': 'JSON object requested, multiple (or no) rows returned'})
        return 200, json.dumps(out[0])
    return 200, json.dumps(out)


async def install(context, dist, origin='http://fpl.local'):
    dist = Path(dist)

    async def route(r):
        req = r.request
        url = req.url
        if '/rest/v1/' in url:
            if req.method == 'OPTIONS':
                return await r.fulfill(status=204, headers={'access-control-allow-origin': '*', 'access-control-allow-headers': '*', 'access-control-allow-methods': '*'})
            status, body = handle(url, req.method, req.headers)
            return await r.fulfill(status=status, body=body, headers={'content-type': 'application/json', 'access-control-allow-origin': '*'})
        path = urlparse(url).path.lstrip('/')
        f = dist / path
        if not path or not f.is_file():
            f = dist / 'index.html'
        ctype = {'js': 'text/javascript', 'css': 'text/css', 'html': 'text/html', 'svg': 'image/svg+xml', 'png': 'image/png',
                 'json': 'application/json', 'webmanifest': 'application/manifest+json', 'woff2': 'font/woff2'}.get(f.suffix.lstrip('.'), 'application/octet-stream')
        await r.fulfill(status=200, body=f.read_bytes(), headers={'content-type': ctype})

    await context.route(origin + '/**', route)
