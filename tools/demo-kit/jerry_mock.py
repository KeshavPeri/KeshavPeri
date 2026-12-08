"""Sample data for filming The Jerry Predictions without its real database."""
import json
from urllib.parse import urlparse, parse_qsl
from pathlib import Path
import fpl_mock

COMP = 'c-2026'
P = [('p1', 'keshav', 'Keshav', 'KE', 1), ('p2', 'anshul', 'Anshul', 'AN', 2), ('p3', 'kshitij', 'Kshitij', 'KI', 3), ('p4', 'parth', 'Parth', 'PA', 4)]
TABLES = {
    'competitions': [{'id': COMP, 'slug': 'the-jerry-predictions-2026-27', 'title': 'THE JERRY PREDICTIONS', 'subtitle': '2026/27 Football Prediction Competition'}],
    'participants': [{'id': i, 'competition_id': COMP, 'slug': s, 'display_name': n, 'monogram': m, 'display_order': o} for i, s, n, m, o in P],
    'prediction_entries': [
        {'participant_id': 'p1', 'competition_id': COMP, 'status': 'draft', 'predictions': {'version': 1,
            'cups': {'UEFA Champions League': 'Arsenal', 'FA Cup': 'Liverpool', 'Carabao Cup': 'Newcastle United'},
            'questions': {'golden-boot': 'Erling Haaland', 'golden-glove': 'David Raya', 'player-of-season': 'Bukayo Saka'},
            'table': {'confirmed': True, 'order': ['arsenal', 'liverpool', 'manchester-city', 'chelsea', 'newcastle-united', 'aston-villa', 'tottenham-hotspur', 'manchester-united', 'brighton-and-hove-albion', 'crystal-palace', 'nottingham-forest', 'afc-bournemouth', 'brentford', 'fulham', 'everton', 'leeds-united', 'sunderland', 'coventry-city', 'ipswich-town', 'hull-city']}}},
        {'participant_id': 'p2', 'competition_id': COMP, 'status': 'locked', 'predictions': {'version': 1, 'cups': {'FA Cup': 'Chelsea'}, 'questions': {'golden-boot': 'Alexander Isak'}}},
        {'participant_id': 'p3', 'competition_id': COMP, 'status': 'draft', 'predictions': {'version': 1, 'cups': {}, 'questions': {}}},
        {'participant_id': 'p4', 'competition_id': COMP, 'status': 'draft', 'predictions': {'version': 1, 'cups': {}, 'questions': {}}},
    ],
}

async def install(context, dist, origin='https://jerry.local', base='/the-jerry-predictions/'):
    dist = Path(dist)
    async def route(r):
        req = r.request
        if '/rest/v1/' in req.url:
            if req.method == 'OPTIONS':
                return await r.fulfill(status=204, headers={'access-control-allow-origin': '*', 'access-control-allow-headers': '*', 'access-control-allow-methods': '*'})
            fpl_mock.TABLES = TABLES
            if req.method == 'PATCH':
                return await r.fulfill(status=200, body=json.dumps([{'participant_id': 'p1'}]), headers={'content-type': 'application/json', 'access-control-allow-origin': '*'})
            status, body = fpl_mock.handle(req.url, req.method, req.headers)
            return await r.fulfill(status=status, body=body, headers={'content-type': 'application/json', 'access-control-allow-origin': '*'})
        path = urlparse(req.url).path
        rel = path[len(base):] if path.startswith(base) else path.lstrip('/')
        f = dist / rel
        if not rel or not f.is_file():
            f = dist / 'index.html'
        ctype = {'.js': 'text/javascript', '.css': 'text/css', '.html': 'text/html', '.svg': 'image/svg+xml', '.png': 'image/png'}.get(f.suffix, 'application/octet-stream')
        await r.fulfill(status=200, body=f.read_bytes(), headers={'content-type': ctype})
    await context.route(origin + '/**', route)
