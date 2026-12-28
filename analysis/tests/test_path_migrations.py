"""Archive migration checks use synthetic contracts and Git history only."""
import copy
import hashlib
import json
from pathlib import Path
import subprocess
import unittest

import test_research_governance as fixtures
from lib.path_migrations import (DAMANI_PATHS, MANIFEST, entries, migration_errors,
                                 question_digest, resolve_historical)
from lib.research_governance import ResearchError, check_registry, execute, receipt_errors, within
from scripts.validate_repository import archived_markdown_target


class PathMigrationTests(unittest.TestCase):
    def setUp(self):
        self.fixture = fixtures.GovernanceTests('test_valid_exposed_exploration')
        self.fixture.setUp()
        self.addCleanup(self.fixture.doCleanups)
        self.root = self.fixture.root
        self.fixture.write('.gitattributes', '* -text\n')
        self.fixture.index['infrastructure_paths'].append('analysis/research/registry.json')
        self.records = []

    def git(self, *args):
        return subprocess.run(['git', '-C', str(self.root), *args], check=True,
                              capture_output=True).stdout.decode().strip()

    def save(self):
        self.fixture.write(MANIFEST, json.dumps({'schema_version': 1, 'files': self.records}))

    def move(self, old, new):
        source, target = self.root / old, self.root / new
        data = source.read_bytes()
        target.parent.mkdir(parents=True, exist_ok=True)
        source.rename(target)
        self.records.append({'from': old, 'to': new,
                             'source_revision': self.base,
                             'sha256': hashlib.sha256(data).hexdigest()})
        self.save()

    def freeze(self):
        self.fixture.freeze()
        self.base = self.git('rev-parse', 'HEAD')
        self.fixture.index['infrastructure_paths'].append(MANIFEST)
        self.fixture.save_index()

    def test_receipt_and_base_gate_preserve_exact_moved_code(self):
        self.fixture.freeze()
        receipt = execute(self.root, 'contract.json', 'before_move')
        receipt_path = receipt.relative_to(self.root).as_posix()
        self.fixture.index['receipts'].append(receipt_path)
        self.freeze()
        saved_receipt = receipt.read_bytes()
        self.move('analysis/run.py', 'analysis/canonical/run.py')
        self.assertEqual(migration_errors(self.root, self.base), [])
        self.assertEqual(check_registry(self.root, base=self.base), [])
        self.assertEqual(receipt_errors(self.root, receipt_path), [])
        self.assertEqual(receipt.read_bytes(), saved_receipt)
        self.assertEqual(within(self.root, 'analysis/run.py'), self.root/'analysis/canonical/run.py')
        self.assertEqual(within(self.root, 'analysis/run.py', exists=False), self.root/'analysis/run.py')
        self.assertIsNone(resolve_historical(self.root, 'analysis/other.py'))

    def test_retired_question_preserves_legacy_files_and_old_illustrations(self):
        folder = 'RQ_Specified/A2_example/'
        retired = 'RQ_Specified/Retired/A2_example/'
        data, svg = 'tables/result.tsv', 'schematics/hypothesis_v1.svg'
        self.fixture.write(folder + data, 'value\n3\n')
        self.fixture.write(folder + svg, self.fixture.guide_xml)
        # The legacy baseline uses LF while migration hashes are byte-exact.
        digest = hashlib.sha256(b'value\n3\n').hexdigest()
        self.fixture.write('analysis/research/legacy_artifacts.json', json.dumps({
            'artifacts': [{'path': folder + data, 'sha256': digest}]}))
        self.freeze()
        for name in (data, svg):
            self.move(folder + name, retired + name)
        self.assertEqual(check_registry(self.root, base=self.base), [])
        self.fixture.write(retired + 'tables/extra.tsv', 'value\n4\n')
        self.assertTrue(any('Unregistered scientific asset' in err and 'extra.tsv' in err
                            for err in check_registry(self.root, base=self.base)))
        self.fixture.write(retired + data, 'value\n5\n')
        self.assertTrue(any('Migrated file missing or changed' in err
                            for err in check_registry(self.root, base=self.base)))

    def return_home(self, home):
        record = {'schema_version': 1, 'files': self.records,
                  'restored_questions': {home: question_digest(self.records)}}
        self.fixture.write(MANIFEST, json.dumps(record))
        for item in self.records:
            (self.root / item['to']).rename(self.root / item['from'])
        return record

    def test_return_verifies_both_bases_and_retains_historical_lookup(self):
        home, archive = 'RQ_Specified/A2_example', 'RQ_Specified/Retired/A2_example'
        table, svg = '/tables/result.tsv', '/schematics/hypothesis_v1.svg'
        self.fixture.write(home + table, 'value\n3\n')
        self.fixture.write(home + svg, self.fixture.guide_xml)
        self.fixture.write(home + '/README.md', 'original\n')
        digest = hashlib.sha256(b'value\n3\n').hexdigest()
        self.fixture.write('analysis/research/legacy_artifacts.json', json.dumps({
            'artifacts': [{'path': home + table, 'sha256': digest}]}))
        self.freeze()
        for name in (table, svg):
            self.move(home + name, archive + name)
        snapshot = archive + '/history/before_retirement/README.md.txt'
        self.move(home + '/README.md', snapshot)
        retired = self.commit_migration()
        self.return_home(home)
        for base in (self.base, retired):
            self.assertEqual(check_registry(self.root, base=base), [])
        self.assertEqual(resolve_historical(self.root, snapshot), self.root / home / 'README.md')
        self.assertEqual(within(self.root, archive + table), self.root / (home + table))
        self.assertIsNone(resolve_historical(self.root, archive + '/unlisted.tsv'))
        self.fixture.write(home + '/extra.tsv', 'value\n4\n')
        self.assertTrue(any('Unregistered scientific asset' in error and 'extra.tsv' in error
                            for error in check_registry(self.root, base=retired)))

    def test_return_rejects_duplicates_loss_and_changed_bytes(self):
        home = 'RQ_Specified/A2_example'
        source, target = home + '/record.txt', 'RQ_Specified/Retired/A2_example/record.txt'
        self.fixture.write(source, 'saved\n')
        self.freeze()
        self.move(source, target)
        self.return_home(home)
        self.fixture.write(target, 'saved\n')
        self.assertTrue(any('reappeared' in e for e in migration_errors(self.root)))
        (self.root / target).unlink()
        self.fixture.write(source, 'changed\n')
        self.assertTrue(any('missing or changed' in e for e in migration_errors(self.root)))
        (self.root / source).unlink()
        self.assertTrue(any('missing or changed' in e for e in migration_errors(self.root)))

    def test_return_only_covers_a_complete_witnessed_retirement(self):
        home = 'RQ_Specified/A2_example'
        for name in ('first', 'second'):
            self.fixture.write(home + '/' + name, name)
        self.freeze()
        for name in ('first', 'second'):
            self.move(home + '/' + name, 'RQ_Specified/Retired/A2_example/' + name)
        retired = self.commit_migration()
        record = self.return_home(home)
        returned = self.commit_migration()
        self.assertEqual(migration_errors(self.root, returned), [])
        self.save()
        self.assertTrue(any('restoration records are immutable' in e
                            for e in migration_errors(self.root, returned)))
        record['files'].pop()
        self.fixture.write(MANIFEST, json.dumps(record))
        with self.assertRaisesRegex(ValueError, 'Incomplete or changed'):
            entries(self.root)
        record['restored_questions'][home] = question_digest(record['files'])
        self.fixture.write(MANIFEST, json.dumps(record))
        self.assertTrue(any('retain every prior entry' in e for e in migration_errors(self.root, retired)))
        record['files'][0]['to'] = 'RQ_Specified/Retired/A2_example/other'
        record['restored_questions'][home] = question_digest(record['files'])
        self.fixture.write(MANIFEST, json.dumps(record))
        with self.assertRaisesRegex(ValueError, 'Invalid retirement route'):
            entries(self.root)
        record['restored_questions'] = {'analysis': question_digest(record['files'])}
        self.fixture.write(MANIFEST, json.dumps(record))
        with self.assertRaisesRegex(ValueError, 'Invalid restored question home'):
            entries(self.root)

    def test_retirement_does_not_authorize_an_unregistered_asset(self):
        old = 'RQ_Specified/A2_example/extra.tsv'
        self.fixture.write(old, 'value\n3\n')
        self.freeze()
        self.move(old, 'RQ_Specified/Retired/A2_example/extra.tsv')
        self.assertTrue(any('Unregistered scientific asset change' in err
                            for err in check_registry(self.root, base=self.base)))

    def test_historical_checkout_requires_original_crlf_attributes(self):
        self.freeze()
        self.move('analysis/run.py', 'analysis/canonical/run.py')
        self.records[0]['source_eol'] = 'crlf'
        self.save()
        self.assertTrue(any('checkout attributes' in e for e in migration_errors(self.root, self.base)))

    def test_contract_bound_crlf_checkout_retains_its_exact_bytes(self):
        old, new = 'analysis/run.py', 'analysis/canonical/run.py'
        self.fixture.write('.gitattributes', '* -text\nanalysis/run.py text eol=crlf\n')
        code = (self.root / old).read_bytes().replace(b'\r\n', b'\n').replace(b'\n', b'\r\n')
        (self.root / old).write_bytes(code)
        self.freeze()
        self.move(old, new)
        self.records[0]['source_eol'] = 'crlf'
        self.save()
        self.assertEqual(migration_errors(self.root, self.base), [])
        (self.root / new).write_bytes(code.replace(b'\r\n', b'\n'))
        self.assertTrue(migration_errors(self.root, self.base))

    def test_changed_missing_and_reappearing_files_fail(self):
        self.freeze()
        self.move('analysis/run.py', 'analysis/canonical/run.py')
        target = self.root/'analysis/canonical/run.py'
        original = target.read_bytes()
        for data in (b'tampered', original.replace(b'\n', b'\r\n')):
            target.write_bytes(data)
            with self.assertRaises(ResearchError):
                within(self.root, 'analysis/run.py')
            self.assertTrue(migration_errors(self.root, self.base))
        target.unlink()
        self.assertTrue(migration_errors(self.root, self.base))
        target.write_bytes(original)
        (self.root/'analysis/run.py').write_bytes(original)
        self.assertTrue(any('reappeared' in e for e in migration_errors(self.root, self.base)))

    def test_unsafe_ambiguous_and_chained_maps_fail(self):
        self.freeze()
        self.move('analysis/run.py', 'analysis/canonical/run.py')
        valid = copy.deepcopy(self.records)
        for path in ('../escape.py', '/absolute.py', 'C:/escape.py', 'dir\\file.py', './alias.py'):
            self.records = copy.deepcopy(valid)
            self.records[0]['to'] = path
            self.save()
            with self.assertRaises(ValueError):
                entries(self.root)
        for extra in (valid[0], dict(valid[0], **{'from':'another.py'}),
                      dict(valid[0], **{'from':valid[0]['to'], 'to':'third.py'})):
            self.records = copy.deepcopy(valid) + [extra]
            self.save()
            with self.assertRaises(ValueError):
                entries(self.root)

    def test_manifest_cannot_redefine_source_bytes_or_revision(self):
        self.freeze()
        self.move('analysis/run.py', 'analysis/canonical/run.py')
        target = self.root/'analysis/canonical/run.py'
        target.write_bytes(b'changed code')
        self.records[0]['sha256'] = hashlib.sha256(target.read_bytes()).hexdigest()
        self.save()
        self.assertTrue(any('source hash' in e for e in migration_errors(self.root, self.base)))
        self.records[0]['source_revision'] = '0'*40
        self.save()
        self.assertTrue(migration_errors(self.root, self.base))

    def test_only_witnessed_damani_second_move_resolves_both_historical_paths(self):
        old, intermediate, final = [prefix + 'config/example.txt' for prefix in DAMANI_PATHS]
        self.fixture.write(old, 'recorded input\n')
        self.freeze()
        original_revision = self.base
        self.move(old, intermediate)
        self.base = self.commit_migration()
        self.move(intermediate, final)
        self.records[-1]['continues_from'] = old
        self.save()
        self.assertEqual(migration_errors(self.root, self.base), [])
        for name in (old, intermediate):
            self.assertEqual(resolve_historical(self.root, name), self.root / final)
        accepted = self.commit_migration()
        self.assertEqual(migration_errors(self.root, accepted), [])

        valid = copy.deepcopy(self.records)
        for key, value in [('to', DAMANI_PATHS[2] + 'different.txt'),
                           ('continues_from', 'another.txt'), ('sha256', '0' * 64)]:
            self.records = copy.deepcopy(valid)
            self.records[-1][key] = value
            self.save()
            with self.assertRaises(ValueError):
                entries(self.root)
        self.records = copy.deepcopy(valid)
        self.records[-1]['source_revision'] = original_revision
        self.save()
        self.assertTrue(migration_errors(self.root, self.base))
        self.records = copy.deepcopy(valid)
        self.records.append(dict(valid[-1], **{'from': final, 'to': 'third.txt',
                                               'continues_from': intermediate}))
        self.save()
        with self.assertRaises(ValueError):
            entries(self.root)
        self.records = valid
        self.save()
        for name in (old, intermediate):
            self.fixture.write(name, 'recorded input\n')
            self.assertTrue(any('reappeared' in e for e in migration_errors(self.root, accepted)))
            (self.root / name).unlink()
        (self.root / final).write_text('changed bytes')
        self.assertTrue(migration_errors(self.root, accepted))

    def test_previously_accepted_map_cannot_be_removed(self):
        self.freeze()
        self.move('analysis/run.py', 'analysis/canonical/run.py')
        self.git('add', '.')
        self.git('-c', 'user.name=Synthetic Test', '-c', 'user.email=test@example.invalid',
                 'commit', '-qm', 'synthetic relocation')
        accepted = self.git('rev-parse', 'HEAD')
        self.records = []
        self.save()
        self.assertTrue(any('immutable' in e for e in migration_errors(self.root, accepted)))

    def test_archived_markdown_link_needs_both_exact_files_and_a_historical_witness(self):
        from lib.path_migrations import final_destinations
        self.fixture.write('paper/note.md', '[Result](../old/result.md)\n')
        self.fixture.write('old/result.md', '# Result\n')
        self.freeze()
        self.move('paper/note.md', 'frozen/note.md')
        self.base = self.commit_migration()
        self.move('old/result.md', 'current/result.md')
        by_source = {r['from']: r for r in self.records}
        dest = final_destinations(self.records)
        hashes = {r['to']: r['sha256'] for r in dest.values()}
        def resolve(source='frozen/note.md', target='old/result.md'):
            return archived_markdown_target(self.root, self.root/source, self.root/target,
                                            by_source, dest, hashes)
        self.assertEqual(resolve(), self.root/'current/result.md')
        self.fixture.write('live/note.md', '[Result](../old/result.md)\n')
        self.assertIsNone(resolve('live/note.md'))
        self.assertIsNone(resolve(target='old/unknown.md'))
        old_revision = by_source['old/result.md']['source_revision']
        by_source['old/result.md']['source_revision'] = self.records[0]['source_revision']
        self.assertIsNone(resolve())
        by_source['old/result.md']['source_revision'] = old_revision
        current = self.root/'current/result.md'
        original = current.read_bytes()
        current.write_bytes(b'tampered destination')
        self.assertIsNone(resolve())
        current.write_bytes(original)
        (self.root/'frozen/note.md').write_bytes(b'changed source')
        self.assertIsNone(resolve())

    def commit_migration(self):
        self.git('add', '.')
        self.git('-c', 'user.name=Synthetic Test', '-c', 'user.email=test@example.invalid',
                 'commit', '-qm', 'synthetic relocation')
        return self.git('rev-parse', 'HEAD')

    def test_gate_accepts_bases_before_and_after_contract_migration(self):
        self.freeze()
        self.move('contract.json', 'canonical/contract.json')
        self.move('analysis/run.py', 'analysis/canonical/run.py')
        migrated_base = self.commit_migration()
        self.assertEqual(check_registry(self.root, base=self.base), [])
        self.assertEqual(check_registry(self.root, base=migrated_base), [])

    def test_damani_contract_verifies_at_each_base_and_refuses_replay(self):
        self.freeze()
        first, middle, last = [prefix + 'config/test.json' for prefix in DAMANI_PATHS]
        (self.root / first).parent.mkdir(parents=True)
        (self.root / 'contract.json').rename(self.root / first)
        self.fixture.index['contracts'] = [first]
        self.fixture.save_index()
        original = self.base = self.commit_migration()
        self.move(first, middle)
        before_map = self.records.pop()
        self.save()
        unwitnessed = self.commit_migration()
        self.records.append(before_map)
        self.save()
        intermediate = self.base = self.commit_migration()
        self.move(middle, last)
        self.records[-1]['continues_from'] = first
        self.records[-1]['source_revision'] = unwitnessed
        self.save()
        self.assertTrue(any('missing from the second source revision' in e
                            for e in migration_errors(self.root, intermediate)))
        self.records[-1]['source_revision'] = intermediate
        self.save()
        final = self.commit_migration()
        for revision in (intermediate, final):
            self.assertEqual(check_registry(self.root, base=revision), [])
        self.assertTrue(migration_errors(self.root, original))
        for path in (first, middle, last):
            with self.assertRaisesRegex(ResearchError, 'cannot be replayed'):
                execute(self.root, path, 'again')

    def test_base_contract_blob_must_match_accepted_migration_hash(self):
        self.freeze()
        self.move('contract.json', 'canonical/contract.json')
        self.commit_migration()
        target = self.root/'canonical/contract.json'
        original = target.read_bytes()
        modified = json.loads(original)
        modified['status'] = 'draft'
        target.write_text(json.dumps(modified), encoding='utf-8')
        corrupted_base = self.commit_migration()
        target.write_bytes(original)
        errors = check_registry(self.root, base=corrupted_base)
        self.assertTrue(any('Prior migrated file hash mismatch' in e for e in errors), errors)

    def test_migrated_code_or_contract_cannot_execute(self):
        self.freeze()
        self.move('analysis/run.py', 'analysis/canonical/run.py')
        with self.assertRaisesRegex(ResearchError, 'cannot be replayed'):
            execute(self.root, 'contract.json', 'after_move')
        self.move('contract.json', 'canonical/contract.json')
        for contract in ('contract.json', 'canonical/contract.json'):
            with self.assertRaisesRegex(ResearchError, 'cannot be replayed'):
                execute(self.root, contract, 'after_move')
        self.assertFalse((self.root/'analysis/research/runs/after_move').exists())


if __name__ == '__main__':
    unittest.main()
