"""Standalone native review composes real definitions without workflow execution."""
import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from poc import native_review as review
from poc.install import content, active_files, ROOT as V2

class NativeReviewTests(unittest.TestCase):
    def test_real_definition_and_authored_guidance_without_model_or_graph(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder); project=root/'project';project.mkdir();overlay=root/'overlay';overlay.mkdir();kh=root/'knowledge'
            before=list(root.rglob('*'))
            packet=review.packet(project,'Review recovery test plan', ['test-engineer'], 'codex', overlay, kh)
            self.assertEqual(packet['execution'],'current-host-subagents');self.assertFalse(packet['goose']);self.assertFalse(packet['langgraph'])
            agent=packet['agents'][0];self.assertIn('test',agent['instructions'].lower());self.assertEqual(agent['assignment'],'Review recovery test plan')
            self.assertTrue(agent['knowledge']);self.assertIn('concrete example',agent['knowledge'][0]['title'])
            self.assertEqual(packet['knowledge']['origin'],'bundled-authored-cards');self.assertEqual(before,list(root.rglob('*')))

    def test_project_role_override_and_maintained_markdown_win(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder);overlay=root/'overlay';overlay.mkdir();project=root/'project';roles=project/'.flow/agents';roles.mkdir(parents=True)
            (roles/'test-engineer.md').write_text('---\nname: test-engineer\ndescription: Custom review role\n---\n\nUse the project-specific test oracle.\n')
            notes=root/'knowledge/notes';notes.mkdir(parents=True)
            (notes/'card.md').write_text('---\nrole: test-engineer\ntitle: Recovery checks\n---\nUse observed failure recovery.\n')
            packet=review.packet(project,'Review recovery', ['test-engineer'],'claude',overlay,notes.parent)
            self.assertIn('project-specific test oracle',packet['agents'][0]['instructions'])
            self.assertEqual(packet['knowledge']['origin'],'maintained-markdown');self.assertEqual(len(packet['agents'][0]['knowledge']),1)

    def test_unknown_duplicate_roles_and_symlink_knowledge_are_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder);overlay=root/'overlay';overlay.mkdir()
            for roles in (['invented'],['test-engineer','test-engineer']):
                with self.assertRaises(ValueError):review.packet(root,'Review',roles,'codex',overlay,root/'knowledge')
            notes=root/'knowledge/notes';notes.mkdir(parents=True);(root/'secret.md').write_text('not a card');(notes/'link.md').symlink_to(root/'secret.md')
            with self.assertRaisesRegex(ValueError,'Symlink'):review.guidance(['test-engineer'],'Review',notes.parent)

    def test_entry_review_does_not_import_goose_or_langgraph(self):
        from poc.entry import main
        with patch.object(review,'main',return_value=0) as dispatch:
            self.assertEqual(main(['review','--request','a design']),0)
        dispatch.assert_called_once_with(['--request','a design'])

    def test_both_native_hosts_receive_review_and_bootstrap_exception(self):
        with tempfile.TemporaryDirectory() as folder:
            home=Path(folder);staged=content(V2,home);active=active_files(V2,home,staged)
            for base in ('.agents/skills','.claude/skills'):
                body=active[home/base/'review/SKILL.md'].decode()
                self.assertIn('native subagent',body);self.assertNotIn('FLOW_V2',body)
                bootstrap=staged[home/base/'flow-v2/SKILL.md'].decode();self.assertIn('Standalone `/review',bootstrap)
