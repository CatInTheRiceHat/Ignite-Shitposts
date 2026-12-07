"""Record Narrator lines straight from ElevenLabs (Eleven v4), without Higgsfield.

  .venv/bin/python scripts/narrator_voice.py lines.txt out_dir --voice VOICE_ID        # shows the plan and cost only
  .venv/bin/python scripts/narrator_voice.py lines.txt out_dir --voice VOICE_ID --go   # records

lines.txt: one line per take, "name|text", for example
  01a|[sarcastic] Oh sure. Put it on your head. THAT will help.
Tone tags and CAPS go in the text. Each take is saved as out_dir/<name>.mp3; an existing take is never overwritten.
The key is ELEVENLABS_API_KEY, from the environment or the .env file in the repository root (never printed).
"""
import argparse
import os
from pathlib import Path
import sys

from paths import REPO, settings

MODEL = 'eleven_v4'


def load_key():
    """Put the key from the root .env into the environment, where the ElevenLabs library looks for it."""
    env = REPO/'.env'
    if not os.environ.get('ELEVENLABS_API_KEY') and env.is_file():
        for row in env.read_text().splitlines():
            name, _, value = row.partition('=')
            if name.strip() == 'ELEVENLABS_API_KEY':
                os.environ['ELEVENLABS_API_KEY'] = value.strip().strip('"\'')
    if not os.environ.get('ELEVENLABS_API_KEY'):
        sys.exit('No ELEVENLABS_API_KEY in the environment or in '+str(env))


def read_lines(path):
    takes = []
    for number, row in enumerate(Path(path).read_text().splitlines(), 1):
        if not row.strip() or row.startswith('#'):
            continue
        name, bar, text = row.partition('|')
        name, text = name.strip(), text.strip()
        if not bar or not name or not text or '/' in name:
            sys.exit(f'{path}:{number}: expected "name|text"')
        takes.append((name, text))
    names = [name for name, _ in takes]
    if len(names) != len(set(names)):
        sys.exit('Two takes have the same name')
    return takes


def main():
    narrator = settings('voices')['speakers']['Narrator']
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('lines')
    p.add_argument('out')
    p.add_argument('--voice', default=narrator.get('elevenlabs_voice_id'), help='ElevenLabs voice id')
    p.add_argument('--stability', type=float, default=narrator['stability'])
    p.add_argument('--similarity', type=float, default=narrator['similarity_boost'])
    p.add_argument('--go', action='store_true', help='really record (spends ElevenLabs credits)')
    a = p.parse_args()
    if not a.voice:
        sys.exit('No ElevenLabs voice chosen yet: pass --voice, or set elevenlabs_voice_id in config/voices.json')

    out = Path(a.out)
    takes = [(n, t) for n, t in read_lines(a.lines) if not (out/f'{n}.mp3').exists()]
    print(f'{len(takes)} takes to record, about {sum(len(t) for _, t in takes)} credits, voice {a.voice}')
    if not a.go:
        print('Nothing recorded. Add --go to record.')
        return

    load_key()
    from elevenlabs import ElevenLabs, VoiceSettings
    client = ElevenLabs()
    out.mkdir(parents=True, exist_ok=True)
    for name, text in takes:
        audio = b''.join(client.text_to_speech.convert(
            voice_id=a.voice, text=text, model_id=MODEL, output_format='mp3_44100_128',
            voice_settings=VoiceSettings(stability=a.stability, similarity_boost=a.similarity)))
        (out/f'{name}.mp3').write_bytes(audio)
        print('saved', out/f'{name}.mp3')


if __name__ == '__main__':
    main()
