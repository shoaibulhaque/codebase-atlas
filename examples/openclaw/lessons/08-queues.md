# Stage 8 lesson: how a lane works

**Before this:** the terms in [stage 8](../roadmap.md#8-queues). OpenClaw commit `6e094c6`.

A **lane** is a named queue with a limit on how many of its tasks can run at once. Without a limit, many sessions starting together could use too much memory and send too many AI requests.

## The data
Each lane stores three things:
- `queue`: tasks that are waiting
- `activeTasks`: tasks that are running
- `maxConcurrent`: the limit

## The code
This code, [shortened from `drainLane`](https://github.com/openclaw/openclaw/blob/6e094c66cb281a5423f7c54595ab8e9e07cadae6/src/process/command-queue.ts#L194), starts waiting tasks:

```ts
while (
  state.activeTasks.size < state.maxConcurrent &&
  state.queue.length > 0
) {
  const entry = dequeueLaneQueue(state.queue);
  state.activeTasks.set(taskId, entry);
  // start the task without waiting for it to finish
}
```

| Code | What it does |
|---|---|
| `while (...)` | Repeats as long as the whole condition is true |
| `activeTasks.size < maxConcurrent` | Checks that fewer tasks are running than allowed |
| `&&` | Requires both conditions to be true |
| `queue.length > 0` | Checks that at least one task is waiting |
| `dequeueLaneQueue(...)` | Removes the next task from the queue and returns it |
| `activeTasks.set(...)` | Records the task as running |

## Trace
The limit is 2 and tasks A, B and C arrive with equal priority.

| Step | `activeTasks` | `queue` | Why |
|---|---|---|---|
| Start | empty | A, B, C | Nothing has started |
| 1st repeat | A | B, C | 0 < 2 |
| 2nd repeat | A, B | C | 1 < 2 |
| Loop stops | A, B | C | 2 < 2 is false |
| A finishes | B, C | empty | A is removed and `drainLane` runs again |

## Failures
Removal happens in a `finally` block, which runs after success or failure. A failed task therefore doesn't keep its place in the lane.

## Trade-offs
A higher limit handles more sessions at once but uses more memory and more AI requests. A lower limit makes tasks wait longer.

## Common mistake
A lane limits how many tasks run in total. It does not keep one session's turns in order. [`admitReplyTurn`](https://github.com/openclaw/openclaw/blob/6e094c66cb281a5423f7c54595ab8e9e07cadae6/src/auto-reply/reply/reply-turn-admission.ts#L67) handles that rule separately.

## Connections
- **From stage 7:** the session key identifies which conversation a turn belongs to.
- **To stages 9 and 10:** once a task starts, OpenClaw prepares the context and calls the model.
