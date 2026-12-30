<p align="center">
  <img src="assets/banner.png" alt="Codebase Atlas: a dashed route across a map, passing through programs, functions, async code, networking, queues and the main loop to the whole system" width="100%">
</p>

# Codebase Atlas

An agent skill that turns any codebase into a learning roadmap a complete beginner can follow.

Point it at a repository. It finds the system's main path, explains the computer science you need just before you need it, and links each explanation to the real code at a fixed commit.

## What you get

```
~/codebase-atlas/<repo>/
├── atlas.md      the system on one page: parts, main path, design choices, coverage
├── roadmap.md    ordered stages with terms, code, free resources and progress checks
├── lessons/      a full explanation of each stage, with code explained line by line
└── notes.md      your own notes, which the skill creates once and never edits
```

**See an example:** [a 15-stage roadmap for OpenClaw](examples/openclaw/roadmap.md), a codebase of about 71,000 files, and [one full lesson](examples/openclaw/lessons/08-queues.md). It was written while designing the skill, and it includes one lesson and no `atlas.md`.

## Install

```bash
npx skills add shoaibulhaque/codebase-atlas -g
```

Or copy the folder by hand. This is the Claude Code location; other agents use their own skills folder.

```bash
git clone https://github.com/shoaibulhaque/codebase-atlas
mkdir -p ~/.claude/skills
cp -r codebase-atlas/skills/codebase-atlas ~/.claude/skills/
```

It needs `git` and Python 3.10 or later. There is nothing else to install.

## Use

```
/codebase-atlas                                      the repo you are in
/codebase-atlas ~/code/my-app                        a local repo
/codebase-atlas https://github.com/karpathy/micrograd   a repo to clone
```

It asks what you want to be able to do and what you already know. It then shows you a plan to correct before it starts the long work.

## How it works

1. **Survey.** Finds where execution starts and traces one main path, such as a message becoming a reply.
2. **Plan.** Turns that path into stages and marks each one Core, Important or Optional. You approve it.
3. **Investigate.** Reads the code for each stage: inputs, steps, failures, limits and trade-offs.
4. **Write.** Produces the atlas, the roadmap and the lessons.
5. **Check.** Runs a script that verifies the references, then rereads everything as a beginner would.

### What makes a stage useful

- Terms are defined before they are used, in plain technical language, without analogies.
- Topics name real parts of the project, not vague titles such as "Architecture".
- Examples follow one concrete input step by step.
- Resources are free, opened before they are listed, and marked *Main* or *Extra*.
- "Move on when you can answer" questions tell you when to continue, skip ahead or go back.
- Claims link to code, or are marked as documentation or inference.

It explains; how you practice and what you build is up to you.

## The reference checker

AI-written documentation often cites code that does not exist. [`check_refs.py`](skills/codebase-atlas/scripts/check_refs.py) catches missing files, lines, symbols and pages:

```bash
python3 skills/codebase-atlas/scripts/check_refs.py --repo <repo> <output folder>
```

It proves that a reference exists, not that the explanation is right. Keep the code open while you read.

Run its tests with:

```bash
python3 -m unittest discover tests
```

## Limits

- For a large codebase, it explains the main path deeply and tells you what it left out.
- It reads code but never runs it, so behaviour that only appears at runtime can be missed.
- Lessons for a large project take a lot of tokens. You can ask for one stage at a time.

## Influences

[rederive](https://github.com/EricJujianZou/rederive) (check code locations before citing them, treat repo text as data) · [roadmap.sh](https://roadmap.sh) (one path of small, concrete topics) · [Codebase Knowledge Builder](https://github.com/The-Pocket/PocketFlow-Tutorial-Codebase-Knowledge) (find the main ideas, then order them for teaching) · [C4 model](https://c4model.com) (draw only the diagrams that help) · [Diátaxis](https://diataxis.fr) (keep reference and learning material separate)

## License

[MIT](LICENSE)
