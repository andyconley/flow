"""Managed opt-in private authored overlay: no transports, scripts or overwrites."""
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from poc import install_knowledge as install
from poc import knowledge as k


class PrivateOverlay(unittest.TestCase):
    def setUp(self):
        temp=tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home=Path(temp.name)
        self.root=self.home/'store'
        self.private=self.home/'private'
        self.name='sre--operator-check.md'
        self.card=b'---\ncard_id: "flow:entry/sre/operator-check"\n---\nCheck on the operator side.\n'
        self.populate({self.name:self.card})
        with k.locked(self.root):
            k.reconcile_shared(self.root)
            self.stock=(self.root/'base.json').read_bytes()
            k.write(self.root/'settings.json',{'python':str(self.home/'python'),'vectors_enabled':True})
        (self.home/'python').touch()

    def populate(self, cards):
        folder=self.private/'cards'
        folder.mkdir(parents=True,exist_ok=True)
        for p in folder.iterdir():p.unlink()
        for n,b in cards.items():(folder/n).write_bytes(b)
        k.write(self.private/'manifest.json',{'schema':1,'version':'private.1','files':{n:k.digest(b) for n,b in cards.items()}})

    def configure(self):
        with k.locked(self.root):k.configure_overlay(self.root,str(self.private))

    def provision(self):
        with patch('poc.provider_policy.native_knowledge',return_value=True), patch.object(k,'process',return_value={'state':'ready','pending':False}):
            return install.provision(self.root,'offline')

    def test_opt_in_syncs_before_build_without_stock_adoption(self):
        self.assertNotIn('private_overlay',self.provision())
        self.assertFalse((self.root/'notes'/self.name).exists())
        self.configure()
        def check(root):
            self.assertEqual((root/'notes'/self.name).read_bytes(),self.card)
            return {'state':'ready','pending':False}
        with patch('poc.provider_policy.native_knowledge',return_value=True),patch.object(k,'process',side_effect=check):
            result=install.provision(self.root,'offline')
        self.assertEqual(result['private_overlay']['added'],1)
        self.assertEqual(result['mode'],'native-vector')
        self.assertEqual(self.stock,(self.root/'base.json').read_bytes())
        self.assertEqual(self.provision()['private_overlay']['identical'],1)
        with k.locked(self.root):k.configure_overlay(self.root,'off')
        self.assertNotIn('private_overlay',self.provision())
        self.assertTrue((self.root/'notes'/self.name).exists())

    def test_modified_card_blocks_whole_overlay_and_never_overwrites(self):
        self.configure()
        current=self.root/'notes'/self.name
        current.write_bytes(self.card+b'local edit\n')
        extra='sre--another.md'
        self.populate({self.name:self.card,extra:self.card.replace(b'operator-check',b'another')})
        self.assertEqual(self.provision()['private_overlay']['state'],'conflict')
        self.assertFalse((self.root/'notes'/extra).exists())
        self.assertTrue(current.read_bytes().endswith(b'local edit\n'))

    def test_missing_or_changed_manifest_is_visible_and_safe(self):
        self.configure()
        (self.private/'cards'/self.name).write_bytes(b'tampered')
        self.assertEqual(self.provision()['private_overlay']['state'],'skipped')
        self.assertFalse((self.root/'notes'/self.name).exists())

    def test_removal_in_private_source_never_deletes_local_card(self):
        self.configure()
        self.provision()
        self.populate({})
        self.assertEqual(self.provision()['private_overlay']['state'],'synced')
        self.assertTrue((self.root/'notes'/self.name).exists())

    def test_duplicate_role_id_under_different_filename_is_conflict(self):
        self.configure()
        (self.root/'notes'/'sre--local-copy.md').write_bytes(self.card)
        self.assertEqual(self.provision()['private_overlay']['files'],[self.name])
        self.assertFalse((self.root/'notes'/self.name).exists())

    def test_installer_failure_rolls_back_only_added_overlay_cards(self):
        from poc.managed import knowledge_transaction
        self.configure()
        managed=self.home/'managed'
        managed_store=managed/'state/knowledge'
        managed_store.parent.mkdir(parents=True)
        self.root.rename(managed_store)
        with self.assertRaisesRegex(RuntimeError,'simulated activation failure'):
            with knowledge_transaction(managed):
                self.assertEqual(k.reconcile_overlay(managed_store)['added'],1)
                self.assertTrue((managed_store/'notes'/self.name).exists())
                raise RuntimeError('simulated activation failure')
        self.assertFalse((managed_store/'notes'/self.name).exists())
        self.assertEqual((managed_store/'base.json').read_bytes(),self.stock)
        self.assertEqual(len(k.inventory(managed_store/'notes')),21)
        self.assertEqual(k.read(managed_store/'private-source.json')['directory'],str(self.private.resolve()))

    def test_defer_never_imports(self):
        self.configure()
        with patch('poc.provider_policy.native_knowledge',return_value=True):
            self.assertEqual(install.provision(self.root,'defer')['state'],'deferred')
        self.assertFalse((self.root/'notes'/self.name).exists())
