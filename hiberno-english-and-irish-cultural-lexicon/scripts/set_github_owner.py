#!/usr/bin/env python3
"""Set the GitHub owner and regenerate the site's absolute URLs in-place."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SLUG = 'hiberno-english-and-irish-cultural-lexicon'
OWNER_RE = re.compile(r'^(?!-)[A-Za-z0-9-]{1,39}(?<!-)$')


def main():
    if len(sys.argv) != 2 or not OWNER_RE.fullmatch(sys.argv[1]):
        raise SystemExit('Usage: python3 scripts/set_github_owner.py GITHUB_USERNAME_OR_ORG')
    owner = sys.argv[1]
    config_path = ROOT / 'site_config.json'
    config = json.loads(config_path.read_text(encoding='utf-8'))
    old_base = config['site_url'].rstrip('/')
    old_owner = config.get('github_owner') or config.get('github_owner_placeholder') or 'YOUR-USERNAME'
    new_base = f'https://{owner.lower()}.github.io/{SLUG}'
    old_repo = f'https://github.com/{old_owner}/{SLUG}'
    new_repo = f'https://github.com/{owner}/{SLUG}'

    files = [ROOT / 'index.html', ROOT / 'README.md', ROOT / 'robots.txt', ROOT / 'sitemap.xml']
    files += list((ROOT / 'journeys').glob('*.html'))
    files += list((ROOT / 'topics').glob('*.html'))
    for path in files:
        text = path.read_text(encoding='utf-8')
        text = text.replace(old_base, new_base)
        text = text.replace(old_repo, new_repo)
        text = text.replace(old_owner, owner)
        text = text.replace('YOUR-USERNAME', owner)
        path.write_text(text, encoding='utf-8')

    config['site_url'] = new_base + '/'
    config['repository_url'] = new_repo
    config['github_owner'] = owner
    config.pop('github_owner_placeholder', None)
    config['note'] = 'GitHub Pages canonical URLs, Open Graph URLs, robots.txt and sitemap.xml use the configured owner.'
    config_path.write_text(json.dumps(config, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'Updated canonical and sitemap URLs for {owner}: {new_base}/')
    print('Review README.md, robots.txt, sitemap.xml and site_config.json before publishing.')


if __name__ == '__main__':
    main()
