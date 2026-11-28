import re
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
AGENTS_DIR = REPO_ROOT / "agents"
SKILLS_DIR = REPO_ROOT / "skills"
RULES_DIR = REPO_ROOT / "rules"

FRONTMATTER_RE = re.compile(
    r"\A---[ \t]*\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|\Z)", re.DOTALL
)
DEFINE_SUBAGENT_PROHIBITION_RE = re.compile(
    r"\b(?:never|not|omits?|prohibit(?:ed)?|ban(?:ned)?|avoid(?:ing)?|4x)\b",
    re.IGNORECASE,
)


def _strip_inline_comment(line: str) -> str:
    in_single = False
    in_double = False
    for idx, ch in enumerate(line):
        if ch == "'" and not in_double:
            in_single = not in_single
        elif ch == '"' and not in_single:
            in_double = not in_double
        elif ch == "#" and not in_single and not in_double:
            if idx == 0 or line[idx - 1].isspace():
                return line[:idx].rstrip()
    return line


def _strip_quotes(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and (
        (value.startswith('"') and value.endswith('"'))
        or (value.startswith("'") and value.endswith("'"))
    ):
        return value[1:-1]
    return value


def _parse_flow_list(raw: str) -> list[str]:
    inner = raw[1:-1].strip()
    if not inner:
        return []
    items = []
    for piece in inner.split(","):
        cleaned = piece.strip()
        if cleaned:
            items.append(_strip_quotes(cleaned))
    return items


def parse_frontmatter(content: str) -> dict:
    match = FRONTMATTER_RE.match(content)
    assert match is not None, "Invalid or unclosed YAML frontmatter fence"
    frontmatter_text = match.group(1)

    data = {}
    current_list_key = None
    flow_key = None
    flow_buffer = []

    for raw_line in frontmatter_text.splitlines():
        line = _strip_inline_comment(raw_line)
        stripped = line.strip()
        if not stripped:
            continue

        if flow_key is not None:
            flow_buffer.append(stripped)
            joined = " ".join(flow_buffer)
            if joined.endswith("]"):
                data[flow_key] = _parse_flow_list(joined)
                flow_key = None
                flow_buffer = []
            continue

        if current_list_key is not None and (
            stripped == "-" or stripped.startswith("- ")
        ):
            item = _strip_quotes(stripped[1:])
            if item:
                data[current_list_key].append(item)
            continue

        if ":" in line:
            key, val = line.split(":", 1)
            key = key.strip()
            val = val.strip()
            current_list_key = None
            if val.startswith("["):
                if val.endswith("]"):
                    data[key] = _parse_flow_list(val)
                else:
                    flow_key = key
                    flow_buffer = [val]
            elif not val:
                data[key] = []
                current_list_key = key
            elif val.lower() == "true":
                data[key] = True
            elif val.lower() == "false":
                data[key] = False
            else:
                data[key] = _strip_quotes(val)
        else:
            current_list_key = None

    assert flow_key is None, f"Unclosed flow sequence for key '{flow_key}'"
    return data


def _is_excluded_doc(rel_path: Path) -> bool:
    parts = rel_path.parts
    if "node_modules" in parts:
        return True
    return any(
        parts[idx : idx + 2] == ("scripts", "test") for idx in range(len(parts) - 1)
    )


class TestAgentDefinitions(unittest.TestCase):
    def test_parse_frontmatter_supports_inline_multiline_and_block_lists(self):
        inline_sample = """---
name: test-inline
description: Fast --- lightweight # inline comment
tools: [read_file, 'edit_file', "write_file",] # trailing comma and comment
enabled: true # boolean comment
---
body
"""
        multiline_flow_sample = """---
name: test-flow
tools: [
  read_file,
  edit_file,
]
---
body
"""
        block_sample = """---
name: test-block
tools: # block comment
  - read_file # item comment
  - 'edit_file'
  - "write_file"
enabled: false
---
body
"""
        inline_fm = parse_frontmatter(inline_sample)
        flow_fm = parse_frontmatter(multiline_flow_sample)
        block_fm = parse_frontmatter(block_sample)

        self.assertEqual(inline_fm.get("name"), "test-inline")
        self.assertEqual(inline_fm.get("description"), "Fast --- lightweight")
        self.assertIs(inline_fm.get("enabled"), True)
        self.assertEqual(
            inline_fm.get("tools"), ["read_file", "edit_file", "write_file"]
        )
        self.assertEqual(flow_fm.get("tools"), ["read_file", "edit_file"])
        self.assertEqual(block_fm.get("name"), "test-block")
        self.assertIs(block_fm.get("enabled"), False)
        self.assertEqual(
            block_fm.get("tools"), ["read_file", "edit_file", "write_file"]
        )
        self.assertEqual(_strip_quotes('"'), '"')

        with self.assertRaises(AssertionError):
            parse_frontmatter("---\nname: unclosed\nUsage: body\n")

    def test_no_custom_agent_files_preventing_4x_quota_burn(self):
        self.assertFalse(
            AGENTS_DIR.exists(),
            "agents/ directory must not exist so custom agents never trigger 4x quota burn (antigravity-cli#1890)",
        )
        dot_agents_dir = REPO_ROOT / ".agents" / "agents"
        self.assertFalse(
            dot_agents_dir.exists(),
            ".agents/agents/ directory must not exist in plugin repository",
        )

    def test_zero_custom_agent_typename_or_define_subagent_instructions(self):
        banned_typenames = (
            'TypeName: "poteto-agent"',
            "TypeName: 'poteto-agent'",
            'TypeName: "comment-sicko"',
            "TypeName: 'comment-sicko'",
        )
        violations: list[str] = []

        for root_dir in (SKILLS_DIR, RULES_DIR):
            for md_path in sorted(root_dir.rglob("*.md")):
                rel = md_path.relative_to(REPO_ROOT)
                if _is_excluded_doc(rel):
                    continue
                rel_posix = rel.as_posix()
                for lineno, line in enumerate(
                    md_path.read_text(encoding="utf-8").splitlines(), 1
                ):
                    for token in banned_typenames:
                        if token in line:
                            violations.append(
                                f"{rel_posix}:{lineno}: banned custom agent {token}"
                            )
                    if "define_subagent" in line and not DEFINE_SUBAGENT_PROHIBITION_RE.search(
                        line
                    ):
                        violations.append(
                            f"{rel_posix}:{lineno}: unprohibited define_subagent usage: {line.strip()}"
                        )

        self.assertEqual(
            violations,
            [],
            "Found custom-agent or define_subagent regressions:\n"
            + "\n".join(violations),
        )

    def test_builtin_worker_and_comment_sicko_contracts_preserved(self):
        worker_path = SKILLS_DIR / "poteto-mode" / "worker.md"
        self.assertTrue(worker_path.is_file(), "skills/poteto-mode/worker.md missing")
        worker_text = worker_path.read_text(encoding="utf-8")
        for token in (
            'TypeName: "self"',
            'TypeName: "research"',
            "Read <path>/worker.md before anything else.",
            "Model the domain first",
            "Prove behavior works on the real surface",
            "Never call `ask_question`",
        ):
            self.assertIn(token, worker_text, f"worker.md missing invariant {token!r}")

        poteto_skill = (SKILLS_DIR / "poteto-mode" / "SKILL.md").read_text(
            encoding="utf-8"
        )
        self.assertIn('TypeName: "self"', poteto_skill)
        self.assertNotIn('TypeName: "poteto-agent"', poteto_skill)

        sicko_ref_path = SKILLS_DIR / "no-comments" / "references" / "comment-sicko.md"
        self.assertTrue(
            sicko_ref_path.is_file(),
            "skills/no-comments/references/comment-sicko.md missing",
        )
        sicko_text = sicko_ref_path.read_text(encoding="utf-8")
        for token in (
            "Yes... Ha ha ha... Yes!",
            "Legal or license headers",
            "// prettier-ignore",
            "public API contract",
            "Issue or RFC links",
            "MUST KILL",
            "eslint-disable",
            "@ts-ignore",
            "@ts-expect-error",
            "/how",
            "/why",
            "Read-only rule",
        ):
            self.assertIn(
                token, sicko_text, f"comment-sicko.md missing invariant {token!r}"
            )

        no_comments_skill = (SKILLS_DIR / "no-comments" / "SKILL.md").read_text(
            encoding="utf-8"
        )
        self.assertIn('TypeName: "research"', no_comments_skill)
        self.assertIn('Role: "Comment Sicko"', no_comments_skill)
        self.assertIn("references/comment-sicko.md", no_comments_skill)


if __name__ == "__main__":
    unittest.main()
