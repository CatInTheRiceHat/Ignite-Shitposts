"""The Tripo prop client against a fake server: no network, no key, no spending."""
import contextlib
import io
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock
import urllib.error

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import tripo_prop as tripo

GLB = b'glTF' + (2).to_bytes(4, 'little') + (20).to_bytes(4, 'little') + b'\0'*8


class FakeTripo:
    def __init__(self, polls, model=GLB):
        self.polls, self.model, self.seen = list(polls), model, []

    def __call__(self, request, timeout=None):
        self.seen.append(request)
        if request.full_url.startswith('https://files.example/'):
            return io.BytesIO(self.model)
        if request.get_method() == 'POST':
            return self.answer({'task_id': 'abc-1'})
        step = self.polls.pop(0)
        if isinstance(step, Exception):
            raise step
        return self.answer(step)

    @staticmethod
    def answer(data):
        return io.BytesIO(json.dumps({'code': 0, 'data': data}).encode())

    def posts(self):
        return [r for r in self.seen if r.get_method() == 'POST']


DONE = {'status': 'success', 'progress': 100, 'output': {'model_url': 'https://files.example/m.glb?sig=1'}}


class TripoTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.ep = Path(tmp.name).resolve()
        self.out = self.ep/'models/cooler_tripo.glb'

    def run_cli(self, fake, *args):
        text = io.StringIO()
        with mock.patch('urllib.request.urlopen', fake), mock.patch('time.sleep'), \
                mock.patch.dict(os.environ, {'TRIPO_API_KEY': 'test-key'}), contextlib.redirect_stdout(text):
            tripo.main([str(a) for a in args])
        return text.getvalue()

    def test_make_saves_model_and_source_and_hides_key(self):
        fake = FakeTripo([{'status': 'queued', 'progress': 0}, {'status': 'running', 'progress': 40}, DONE])
        text = self.run_cli(fake, 'make', self.ep, 'cooler', 'A red cooler.')
        self.assertEqual(self.out.read_bytes(), GLB)
        source = (self.out.parent/'SOURCES.txt').read_text()
        self.assertIn('abc-1', source)
        self.assertIn('A red cooler.', source)
        self.assertNotIn('test-key', text+source)
        body = json.loads(fake.posts()[0].data)
        self.assertEqual((body['model'], body['pbr'], body['texture']), ('v3.1-20260211', False, True))
        self.assertIsNone(fake.seen[-1].get_header('Authorization'))

    def test_dropped_poll_is_retried_without_paying_twice(self):
        fake = FakeTripo([urllib.error.URLError('dropped'), DONE])
        self.run_cli(fake, 'make', self.ep, 'cooler', 'A red cooler.')
        self.assertEqual(len(fake.posts()), 1)
        self.assertTrue(self.out.exists())

    def test_failed_task_keeps_its_id_and_leaves_no_model(self):
        fake = FakeTripo([{'status': 'failed', 'error_code': 2008, 'error_message': 'no'}])
        with self.assertRaisesRegex(tripo.TripoError, 'abc-1 failed'):
            self.run_cli(fake, 'make', self.ep, 'cooler', 'A red cooler.')
        self.assertFalse(self.out.exists())
        self.assertIn('abc-1', (self.out.parent/'SOURCES.txt').read_text())

    def test_cut_off_download_is_refused_then_fetch_recovers_it(self):
        with self.assertRaisesRegex(tripo.TripoError, 'complete .glb'):
            self.run_cli(FakeTripo([DONE], GLB[:-3]), 'make', self.ep, 'cooler', 'A red cooler.')
        self.assertFalse(self.out.exists())
        again = FakeTripo([DONE])
        self.run_cli(again, 'fetch', self.ep, 'cooler', 'abc-1')
        self.assertEqual(again.posts(), [])
        self.assertTrue(self.out.exists())

    def test_existing_model_and_dry_run_send_nothing(self):
        fake = FakeTripo([])
        self.run_cli(fake, 'make', self.ep, 'cooler', 'A red cooler.', '--dry-run')
        self.out.parent.mkdir()
        self.out.write_bytes(b'keep')
        with self.assertRaisesRegex(tripo.TripoError, 'already there'):
            self.run_cli(fake, 'make', self.ep, 'cooler', 'A red cooler.')
        self.assertEqual(self.out.read_bytes(), b'keep')
        self.assertEqual(fake.seen, [])

    def test_key_is_read_from_env_file(self):
        env = self.ep/'.env'
        env.write_text('ELEVENLABS_API_KEY=other\nTRIPO_API_KEY="from-file"\n')
        with mock.patch.dict(os.environ, {'TRIPO_API_KEY': ''}):
            self.assertEqual(tripo.api_key(env), 'from-file')
            env.write_text('ELEVENLABS_API_KEY=other\n')
            with self.assertRaisesRegex(tripo.TripoError, 'No TRIPO_API_KEY'):
                tripo.api_key(env)


if __name__ == '__main__':
    unittest.main()
