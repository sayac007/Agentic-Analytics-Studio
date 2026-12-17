"""Guards for the review steps in AGENTS.md: skill files exist and security findings stay out of Git."""
from pathlib import Path
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ('workorder-pushback', 'rethink')


class ReviewSteps(unittest.TestCase):
    def test_skill_files_exist_with_matching_name(self):
        for name in SKILLS:
            with self.subTest(skill=name):
                text = (ROOT / '.claude' / 'skills' / name / 'SKILL.md').read_text(encoding='utf-8')
                self.assertTrue(text.startswith('---\n'))
                self.assertIn(f'\nname: {name}\n', text)
                self.assertIn('\ndescription: ', text)

    def test_agents_md_points_to_skill_files(self):
        agents = (ROOT / 'AGENTS.md').read_text(encoding='utf-8')
        for name in SKILLS:
            with self.subTest(skill=name):
                self.assertIn(f'.claude/skills/{name}/SKILL.md', agents)

    def test_security_findings_folder_is_ignored_and_untracked(self):
        git = ['git', '-C', str(ROOT)]
        try:
            inside = subprocess.run(git + ['rev-parse', '--is-inside-work-tree'],
                                    capture_output=True, text=True)
        except FileNotFoundError:
            self.skipTest('git not installed')
        if inside.returncode != 0:
            self.skipTest('not a git checkout')
        ignored = subprocess.run(git + ['check-ignore', '-q', 'reviews/security/finding.md'])
        self.assertEqual(ignored.returncode, 0, 'reviews/security/ must be ignored by Git')
        tracked = subprocess.run(git + ['ls-files', 'reviews/security'],
                                 capture_output=True, text=True, check=True)
        self.assertEqual(tracked.stdout, '', 'no file under reviews/security/ may be tracked')


if __name__ == '__main__':
    unittest.main()
