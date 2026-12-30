# Output format

Contents: [Writing style](#writing-style) · [Citations](#citations) · [atlas.md](#atlasmd) · [roadmap.md](#roadmapmd) · [Lessons](#lessons)

## Writing style

- **Technical and plain.** Define a thing by what it is and does. Do not use real-world analogies: no restaurants, tills or post offices. They are imprecise, and the learner then has to unlearn them.
- **One new idea at a time.** Define a term before using it. If an explanation needs two new ideas, split it.
- **Name real things.** Write "How `runLoop` calls the model again", not "Agent architecture".
- **Show values.** Trace a concrete input instead of describing behaviour in general.
- **Short sentences.** Use the same word for the same thing every time.
- **Only useful diagrams.** Draw one when order, structure or relationships are hard to see in text. Use Mermaid with at most about 15 nodes. A database application may need an entity diagram; a compiler needs its pipeline.
- **No invented numbers.** Give sizes as Small, Medium or Large, not hours.

## Citations

- **Hosted repo:** link to the exact commit, such as `https://github.com/<owner>/<repo>/blob/<full sha>/<path>#L<line>`. Use the function or type name in backticks as the link text, so the checker can find it.
- **Local repo without a public host:** write `path/to/file.py:42` in backticks.
- Code links need no label. Mark a claim that comes only from documentation *(docs)*, and your own reasoning about why something was designed a certain way *(inference)*.
- If you shorten a code excerpt, say so.

## atlas.md

1. **What it does**, in three sentences, for someone who has never used it
2. **Revision:** repo, full commit SHA and date
3. **Parts:** a table of the main parts, what each is responsible for and where it lives
4. **Main path:** one diagram, then numbered steps with code links
5. **Design choices:** for each, the problem, the choice, its cost and an alternative
6. **Coverage:** every top-level folder marked explained, summarized or not covered

## roadmap.md

### Order

Build the stages around the main path.

- **Part A: read code.** Only the programming ideas this repo needs. Skip what the learner already knows.
- **Part B: follow the main path.** One stage per step.
- **Part C: safety, extension and operation.** What surrounds the main path.

Place each general idea just before the code that uses it. Use as many stages as the system needs: about 5 for a tiny library, about 15 for a large application.

### Opening sections

1. What the learner is assumed to know, the goal, and the commit
2. A Mermaid diagram of the path
3. A stage table: size, priority, and which stages come first
4. **How to learn from this:** how to work through a stage, and what to do when code is hard to read
5. **How to progress:** when to skip, continue or go back, how to review, and milestones that state an ability

### Each stage

```markdown
## 8. Queues
| Term | Meaning |
|---|---|
| Queue | A list of waiting work. Usually, the item added first is taken first. |

**In <project>**
- What it does here, with code links, default values and known risks.

**Resources**
- *Main:* Source, [Title](link), "Exact section" only
- *Extra:* Source, [Title](link)

**Move on when you can answer**
1. A question about this system, answerable from this stage.

**Full lesson:** [lessons/08-queues.md](lessons/08-queues.md)
```

*Main* is needed. *Extra* is only for when something is still unclear. Link a lesson only once it exists.

### Closing sections

- **Final check:** explain the whole main path from memory, as a numbered list of what to include
- **What this roadmap leaves out**

## Lessons

A lesson explains one stage fully. Use these sections, and leave out any that do not apply:

1. **The problem:** what goes wrong without this part
2. **The idea:** the general concept, from its definition up
3. **The data:** what is stored, with its fields and an example value
4. **The code:** a short excerpt with its link, then a table explaining it line by line, including syntax not taught yet
5. **Trace:** one concrete input, step by step, showing how the values change
6. **Failures:** what can go wrong, and what the code does then
7. **Trade-offs:** what the design gains and costs, and an alternative
8. **Common mistakes:** ideas that are easily confused, stated precisely
9. **Connections:** the stages before and after, and what passes between them

Keep excerpts under about 25 lines. Split a longer function into steps and explain each.
