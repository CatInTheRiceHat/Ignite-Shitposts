#!/usr/bin/env python3
"""Make a 3D prop (.glb for Blender) with the Tripo API.

  python3 workflow/scripts/tripo_prop.py balance
  python3 workflow/scripts/tripo_prop.py make <episode> <name> "A red picnic cooler box with a white lid." [--dry-run]
  python3 workflow/scripts/tripo_prop.py fetch <episode> <name> <task_id>     pick up a paid task that was interrupted

`make` SPENDS MONEY (listed_price_usd in config/props.json, each). The other two do not.
The model goes to episodes/<episode>/models/<name>_tripo.glb; its prompt and task id go in SOURCES.txt beside it.
The key is TRIPO_API_KEY, from the environment or the .env file in the repository root. It is never printed.
Tripo deletes its copy after 7 days. A create request is never re-sent: if its answer is lost it may still be charged.
"""
import argparse
from datetime import date
import json
import os
from pathlib import Path
import re
import sys
import time
import urllib.error
import urllib.request

sys.path.insert(0, str(Path(__file__).resolve().parent))
from paths import REPO, episode_path, settings

BASE = 'https://openapi.tripo3d.ai/v3'
AGENT = 'prop-client/1.0'
ENDED_BADLY = ('failed', 'cancelled', 'banned', 'expired')


class TripoError(RuntimeError):
    def __init__(self, message, http=None):
        super().__init__(message)
        self.http = http


def api_key(env_file=REPO/'.env'):
    key = os.environ.get('TRIPO_API_KEY', '').strip()
    if not key and env_file.is_file():
        for line in env_file.read_text().splitlines():
            m = re.match(r'\s*(?:export\s+)?TRIPO_API_KEY\s*=\s*(.*)$', line)
            if m:
                key = m.group(1).strip().strip('"\'')
    if not key:
        raise TripoError(f'No TRIPO_API_KEY yet. Add a line TRIPO_API_KEY=... to {env_file}')
    return key


def call(method, path, key, body=None):
    request = urllib.request.Request(
        BASE+path, method=method, data=None if body is None else json.dumps(body).encode(),
        headers={'Authorization': f'Bearer {key}', 'Content-Type': 'application/json', 'User-Agent': AGENT})
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            answer = json.load(response)
    except urllib.error.HTTPError as error:
        raw = error.read().decode(errors='replace')
        try:
            e = json.loads(raw)
            text = f"code {e.get('code')}: {e.get('message')} {e.get('suggestion') or ''}".strip()
        except (ValueError, AttributeError):
            text = raw[:200]
        raise TripoError(f'Tripo said no (HTTP {error.code}) {text}', error.code) from None
    except (OSError, ValueError) as error:
        raise TripoError(f'Could not read an answer from Tripo: {error}') from error
    if answer.get('code') != 0:
        raise TripoError(f"Tripo error {answer.get('code')}: {answer.get('message')}", 200)
    return answer['data']


def wait(task_id, key, timeout=900, every=2):
    """Asking again is free, so dropped connections, 429 and 5xx are retried until the timeout."""
    end, shown = time.monotonic()+timeout, None
    while time.monotonic() < end:
        try:
            task = call('GET', f'/tasks/{task_id}', key)
        except TripoError as error:
            if error.http is not None and error.http != 429 and error.http < 500:
                raise
            time.sleep(every*3)
            continue
        status = task.get('status')
        if (status, task.get('progress')) != shown:
            shown = (status, task.get('progress'))
            print(f'  {status} {task.get("progress", 0)}%', flush=True)
        if status == 'success':
            return task
        if status in ENDED_BADLY:
            raise TripoError(f"Task {task_id} {status}: {task.get('error_code')} {task.get('error_message')}", 200)
        time.sleep(every)
    raise TripoError(f'Task {task_id} is still going after {timeout} s. Pick it up later with: fetch')


def download(url, out):
    """The link is signed, so the key is not sent with it."""
    if not url.startswith('https://'):
        raise TripoError('The model link is not https')
    part = out.with_name(out.name+'.part')
    request = urllib.request.Request(url, headers={'User-Agent': AGENT})
    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            data = response.read()
    except OSError as error:
        raise TripoError(f'Model made, but the download failed: {error}') from error
    if data[:4] != b'glTF' or int.from_bytes(data[8:12], 'little') != len(data):
        raise TripoError('The downloaded file is not a complete .glb')
    part.write_bytes(data)
    part.rename(out)


def target(episode, name):
    folder = episode_path(episode)
    if not folder.is_dir():
        raise TripoError(f'No episode folder {folder}')
    if not re.fullmatch(r'[a-z0-9_]+', name):
        raise TripoError('Prop names are small letters, digits and _')
    out = folder/'models'/f'{name}_tripo.glb'
    if out.exists():
        raise TripoError(f'{out} is already there. Use another name; earlier models are kept.')
    return out


def note(out, text):
    out.parent.mkdir(exist_ok=True)
    with (out.parent/'SOURCES.txt').open('a') as f:
        f.write(text+'\n')


def finish(task_id, out, key):
    task = wait(task_id, key)
    url = (task.get('output') or {}).get('model_url')
    if not url:
        raise TripoError(f'Task {task_id} has no model link (Tripo deletes models after 7 days)')
    download(url, out)
    print(f'Saved {out} ({out.stat().st_size/1e6:.1f} MB)')


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='do', required=True)
    sub.add_parser('balance')
    m = sub.add_parser('make')
    f = sub.add_parser('fetch')
    for p in (m, f):
        p.add_argument('episode')
        p.add_argument('name')
    m.add_argument('prompt')
    m.add_argument('--dry-run', action='store_true', help='show the request and stop; needs no key')
    f.add_argument('task_id')
    a = ap.parse_args(argv)

    if a.do == 'balance':
        b = call('GET', '/account/balance', api_key())
        print(f"Balance {b.get('balance_amount')} {b.get('currency')}, held for running tasks {b.get('frozen_amount')}")
        return
    out = target(a.episode, a.name)
    if a.do == 'fetch':
        if not re.fullmatch(r'[A-Za-z0-9_-]+', a.task_id):
            raise TripoError('That is not a task id')
        out.parent.mkdir(exist_ok=True)
        finish(a.task_id, out, api_key())
        return
    cfg = settings('props')
    body = {**cfg['request'], 'prompt': f"{a.prompt.strip()} {cfg['prompt_ending']}"}
    if len(body['prompt']) > 1024:
        raise TripoError(f"Prompt is {len(body['prompt'])} characters with its ending; Tripo takes 1024")
    if a.dry_run:
        print(json.dumps(body, indent=2))
        print(f"Would save {out}\nListed price ${cfg['listed_price_usd']:.2f}. Nothing sent.")
        return
    key = api_key()
    task_id = call('POST', '/generation/text-to-model', key, body)['task_id']
    print(f'Task {task_id}', flush=True)
    note(out, f"{out.name}   Tripo API {body['model']}   task {task_id}   {date.today()}   \"{body['prompt']}\"")
    finish(task_id, out, key)


if __name__ == '__main__':
    try:
        main()
    except TripoError as error:
        sys.exit(str(error))
