#!/usr/bin/env python3
"""Validate JSON, CSV, UTF-8, archive coverage, static pages and crawl files."""
import csv
import json
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'
EXPECTED_TOPICS = {
    'hiberno-english-slang-intoxication': 262,
    'river-shannon-counties': 11,
    'irish-haunted-locations-folklore': 464,
    'irish-traditional-and-ceili-dances': 371,
    'gaeilge-toys-and-gifts-vocabulary': 466,
}

archive_path = DATA / 'archive.json'
with archive_path.open(encoding='utf-8') as f:
    archive = json.load(f)
assert archive['coverage']['journey_count'] == 68
assert archive['coverage']['question_count'] == 476
assert [j['journey_number'] for j in archive['journeys']] == list(range(1, 69))

answer_count = collapsed_count = question_count = 0
for journey in archive['journeys']:
    assert len(journey['questions']) == 7, journey['journey_number']
    for expected_qnum, q in enumerate(journey['questions'], 1):
        assert q['question_number'] == expected_qnum
        question_count += 1
        q_answers = q_collapsed = 0
        for tier in q['tiers']:
            assert tier['familiarity_tier_km'] in {10, 25, 40, 55, 75, 100}
            assert tier['answer_count'] == len(tier['answers'])
            for answer in tier['answers']:
                assert answer['term'].strip()
                assert '\ufffd' not in answer['term']
                q_answers += 1
                if answer['in_collapsed_section']:
                    q_collapsed += 1
        assert q['answer_count'] == q_answers
        assert q['collapsed_answer_count'] == q_collapsed
        answer_count += q_answers
        collapsed_count += q_collapsed
assert question_count == archive['coverage']['question_count']
assert answer_count == archive['coverage']['answer_count']
assert collapsed_count == archive['coverage']['collapsed_answer_count']

# Parse every JSON file; skip reloading the large archive already parsed above.
json_count = 1
for path in DATA.rglob('*.json'):
    if path == archive_path:
        continue
    with path.open(encoding='utf-8') as f:
        data = json.load(f)
    json_count += 1
    if path.parent == DATA and path.stem in EXPECTED_TOPICS:
        assert data['record_count'] == len(data['items']) == EXPECTED_TOPICS[path.stem]
        assert all('\ufffd' not in item['term'] for item in data['items']), path.name

# Parse every CSV row and require consistent column counts and valid UTF-8.
csv_row_counts = {}
for path in DATA.rglob('*.csv'):
    count = 0
    with path.open(encoding='utf-8', newline='') as f:
        reader = csv.reader(f)
        header = next(reader, None)
        assert header, f'Empty CSV: {path}'
        for row in reader:
            assert len(row) == len(header), f'Inconsistent CSV row: {path}, row {count + 2}'
            assert not any('\ufffd' in value for value in row), f'UTF-8 replacement character in {path}'
            count += 1
    csv_row_counts[path.relative_to(DATA).as_posix()] = count
assert csv_row_counts['archive.csv'] == answer_count
assert csv_row_counts['source_manifest.csv'] == 68
for slug, expected in EXPECTED_TOPICS.items():
    with (DATA / f'{slug}.json').open(encoding='utf-8') as f:
        data = json.load(f)
    assert data['record_count'] == csv_row_counts[f'{slug}.csv'] == expected

with (DATA / 'general-trivia' / 'questions.json').open(encoding='utf-8') as f:
    general = json.load(f)
assert csv_row_counts['general-trivia/answers.csv'] == general['answer_count']
assert general['question_count'] == len(general['questions'])

# Confirm the HTML pages and sitemap targets exist locally.
assert (ROOT / 'index.html').is_file()
assert len(list((ROOT / 'journeys').glob('*.html'))) == 68
assert len(list((ROOT / 'topics').glob('*.html'))) == 5
for path in [ROOT / 'index.html', *sorted((ROOT / 'journeys').glob('*.html')), *sorted((ROOT / 'topics').glob('*.html'))]:
    text = path.read_text(encoding='utf-8')
    assert '<h1>' in text and '<meta name="description"' in text and 'property="og:title"' in text, path
    assert '\ufffd' not in text, path

sitemap_path = ROOT / 'sitemap.xml'
tree = ET.parse(sitemap_path)
locs = [node.text for node in tree.findall('.//{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
assert len(locs) == 91
config = json.loads((ROOT / 'site_config.json').read_text(encoding='utf-8'))
site_base = config['site_url'].rstrip('/')
for loc in locs:
    parsed = urlparse(loc)
    assert loc.startswith(site_base + '/')
    relative = parsed.path.split('/' + config['site_url'].rstrip('/').split('/')[-1] + '/', 1)[-1]
    # Project Pages includes the repository name as the first path segment.
    relative = parsed.path.split('/' + 'hiberno-english-and-irish-cultural-lexicon' + '/', 1)[-1]
    assert (ROOT / relative).is_file(), f'Missing sitemap target: {relative}'
robots = (ROOT / 'robots.txt').read_text(encoding='utf-8')
assert 'User-agent: *' in robots and 'Allow: /' in robots
assert f'Sitemap: {site_base}/sitemap.xml' in robots
assert (ROOT / '.nojekyll').is_file()

# Check that the owner-replacement helper is syntactically valid without changing the placeholder.
helper = (ROOT / 'scripts' / 'set_github_owner.py').read_text(encoding='utf-8')
compile(helper, 'set_github_owner.py', 'exec')

print(f'OK — {len(archive["journeys"])} journeys, {question_count} questions, {answer_count:,} answer rows, {collapsed_count:,} originally collapsed entries.')
print(f'Validated {json_count} JSON files, {len(csv_row_counts)} CSV files, {len(locs)} sitemap URLs, 68 journey pages and five topic pages.')
