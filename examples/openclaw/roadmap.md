# OpenClaw roadmap for beginners

**Assumes:** you can use a computer. No programming knowledge needed.
**Goal:** explain how OpenClaw works, find the code for any main feature, and understand the computer science behind it.
**Based on:** OpenClaw commit `6e094c6`. Code links point to that exact version, so line numbers stay correct.

OpenClaw is an AI assistant that runs on your own computer. You message it from apps such as Telegram or Slack. It sends your message to an AI model, runs any actions the model requests, and sends back a reply.

## The path

```mermaid
flowchart TD
  subgraph A[Part A: read code]
    S1[1 Programs] --> S2[2 JavaScript basics] --> S3[3 Project structure] --> S4[4 Asynchronous code]
  end
  subgraph B[Part B: follow one message]
    S5[5 Networking] --> S6[6 Access control] --> S7[7 Channels and sessions] --> S8[8 Queues] --> S9[9 Language models] --> S10[10 Agent loop] --> S11[11 Storage]
  end
  subgraph C[Part C: safety and extension]
    S12[12 Sandboxing] --> S13[13 Plugins] --> S14[14 Scheduling and subagents] --> S15[15 Tests and operation]
  end
  S4 --> S5
  S11 --> S12
```

| Stage | Size | Priority | Needs |
|---|---|---|---|
| 1 Programs | Small | Core | – |
| 2 JavaScript basics | Large | Core | 1 |
| 3 Project structure | Medium | Core | 2 |
| 4 Asynchronous code | Large | Core | 2, 3 |
| 5 Networking | Medium | Core | 4 |
| 6 Access control | Medium | Important | 5 |
| 7 Channels and sessions | Medium | Core | 5 |
| 8 Queues | Medium | Core | 4, 7 |
| 9 Language models | Medium | Core | 5 |
| 10 Agent loop | Large | Core | 4, 9 |
| 11 Storage | Medium | Important | 7 |
| 12 Sandboxing | Medium | Important | 10 |
| 13 Plugins | Medium | Important | 3, 10 |
| 14 Scheduling and subagents | Small | Optional | 8, 10 |
| 15 Tests and operation | Small | Important | 3 |

Size compares the stages with each other. It is not a time estimate.

## How to learn from this

**For each stage, in this order:**
1. **Read the terms** in the table. Aim to recognise them, not memorise them.
2. **Study the resources** marked *Main*. Open *Extra* only if something is still unclear.
3. **Open the OpenClaw code** listed. Read the function's name, its inputs and what it returns before reading the lines inside it.
4. **Trace one input.** Choose a specific value, such as the message "hello", and write down what each step does to it.
5. **Answer the "Move on when" questions** in your own words, without looking. Then check your answers against the code.

**When code is hard to read**
- Skip logging, timing and error-reporting lines on the first pass. OpenClaw has many of them.
- Look up one unknown word at a time, then return to the same line.
- If a function calls five others, read their names first. Open only the one you need.
- After a serious attempt, ask an AI: "Explain lines X to Y of this file. I know A and B, but not C." Check its answer against the code.

**How to progress**
- **Already know a stage?** Try its "Move on when" questions first. If you can answer them all, skip it.
- **Can answer most of them?** Continue, and note the gap in `notes.md`. Later stages reuse earlier ideas.
- **Can't answer the first one?** Return to the *Main* resource, not to a new one.
- **Don't wait to master Part A.** Stages 1–4 only need to be good enough to read code. You'll improve through Part B.
- **Review:** before starting a new stage, answer one question from the previous stage and one from an older one.

**Milestones**
- **After Part A:** you can open an unfamiliar file and say roughly what each function does.
- **After stage 8:** you can explain how a message reaches the point where the AI is called.
- **After stage 11:** you can describe a message's full journey, from arrival to saved reply.
- **After Part C:** you can explain the main design choices and their risks, and find where a change belongs.

---

# Part A: read code

## 1. Programs
| Term | Meaning |
|---|---|
| File, folder, path | A path is the text address of a file, such as `src/process/lanes.ts`. |
| Source code | Text files containing instructions written in a programming language. |
| Program and process | A program is stored instructions. A process is one running copy, with its own memory. |
| Terminal | A text interface for starting programs by typing commands. |
| Command arguments | Values typed after a command. In `openclaw gateway`, `gateway` is the argument. |

**In OpenClaw**
- [`openclaw.mjs`](https://github.com/openclaw/openclaw/blob/6e094c66cb281a5423f7c54595ab8e9e07cadae6/openclaw.mjs) is the file that runs when you type `openclaw`.
- The **Gateway** is OpenClaw's main process. It keeps running and handles all messages.
- `~/.openclaw` is the folder where it keeps its data. `~` means your home folder.

**Resources**
- *Main:* MDN, [Dealing with files](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Environment_setup/Dealing_with_files)
- *Main:* MDN, [Command line crash course](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Environment_setup/Command_line)

**Move on when you can answer**
1. What is the difference between a program and a process?
2. What does the path `src/process/lanes.ts` tell you?

## 2. JavaScript basics
OpenClaw is mostly written in TypeScript, which is JavaScript with extra checks. Learn JavaScript first.

| Term | Meaning |
|---|---|
| Variable | A name that refers to a value. `const` cannot be reassigned; `let` can. |
| String, number, boolean | Text, a number, and `true` or `false`. |
| Array | An ordered list: `["a", "b"]`. `list.length` gives the number of items. |
| Object | Named values: `{ id: 1, text: "hello" }`. `message.text` reads one. |
| `if` | Runs code only when a condition is true. |
| `while`, `for` | Repeat code. |
| Function | A named block of code that takes inputs (parameters) and can return an output. |

**In OpenClaw**
- [`lanes.ts`](https://github.com/openclaw/openclaw/blob/6e094c66cb281a5423f7c54595ab8e9e07cadae6/src/process/lanes.ts) is a good first file. It mostly defines names, such as `Main = "main"`, that other files use.

**Resources**
- *Main:* javascript.info, [Variables](https://javascript.info/variables), [Conditions](https://javascript.info/ifelse), [Loops](https://javascript.info/while-for), [Functions](https://javascript.info/function-basics), [Objects](https://javascript.info/object), [Arrays](https://javascript.info/array)
- *Extra:* javascript.info, [An introduction to JavaScript](https://javascript.info/intro)

**Move on when you can answer**
1. What does `queue.length > 0` check?
2. In `function add(a, b) { return a + b }`, which parts are the inputs and the output?
3. How do you read `text` from `{ id: 1, text: "hello" }`?

## 3. Project structure
| Term | Meaning |
|---|---|
| Type | A description of which values are allowed. `count: number` means `count` must be a number. |
| TypeScript | JavaScript plus types. Mistakes can be found before the program runs. |
| Module | A file that shares code using `export` and uses other files' code using `import`. |
| Package | Code with a name and version that other projects can install. |
| Dependency | A package that a project needs. |
| Node.js | The program that runs JavaScript outside a browser. |
| Git commit | A saved version of the whole project, identified by a code such as `6e094c6`. |

**In OpenClaw**

| Location | Contains |
|---|---|
| [`package.json`](https://github.com/openclaw/openclaw/blob/6e094c66cb281a5423f7c54595ab8e9e07cadae6/package.json) | Project name, dependencies and commands |
| [`src/`](https://github.com/openclaw/openclaw/tree/6e094c66cb281a5423f7c54595ab8e9e07cadae6/src) | The main program |
| [`packages/`](https://github.com/openclaw/openclaw/tree/6e094c66cb281a5423f7c54595ab8e9e07cadae6/packages) | Reusable parts, including the agent loop |
| [`extensions/`](https://github.com/openclaw/openclaw/tree/6e094c66cb281a5423f7c54595ab8e9e07cadae6/extensions) | Plugins for chat apps, AI models and tools |
| [`docs/`](https://github.com/openclaw/openclaw/tree/6e094c66cb281a5423f7c54595ab8e9e07cadae6/docs) | Documentation |

**Resources**
- *Main:* javascript.info, [Export and import](https://javascript.info/import-export)
- *Main:* TypeScript Handbook, [Everyday types](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html)
- *Main:* Node.js, [Introduction to Node.js](https://nodejs.org/learn/getting-started/introduction-to-nodejs)
- *Extra:* Node.js, [Introduction to npm](https://nodejs.org/learn/getting-started/an-introduction-to-the-npm-package-manager)
- *Extra:* Pro Git, [Recording changes](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository)

**Move on when you can answer**
1. What does `import { CommandLane } from "./lanes.js"` do?
2. Which folder would you search for the Telegram code, and why?
3. What does `lane: string` tell you?

## 4. Asynchronous code
| Term | Meaning |
|---|---|
| Blocking | Code that prevents other code in the same thread from running until it finishes. |
| Asynchronous operation | Work, such as a network request, that finishes later while other code runs. |
| Event loop | The part of Node.js that runs a waiting piece of code when its operation is ready. |
| Callback | A function passed to other code, to be called later. |
| Promise | An object representing a result that isn't available yet. It ends as fulfilled or rejected. |
| `async` / `await` | `await` pauses this function until a Promise finishes. Other code can still run. |
| `try` / `catch` | `catch` runs when code inside `try` fails. |
| `AbortSignal` | An object that tells running code it should stop. |

**In OpenClaw**
- [`runLoop`](https://github.com/openclaw/openclaw/blob/6e094c66cb281a5423f7c54595ab8e9e07cadae6/packages/agent-core/src/agent-loop.ts#L140) is an `async` function. It repeatedly checks `signal.aborted`, so a run can be stopped between steps.

**Resources**
- *Main:* javascript.info, [Callbacks](https://javascript.info/callbacks), [Promise](https://javascript.info/promise-basics), [Async/await](https://javascript.info/async-await), [try...catch](https://javascript.info/try-catch)
- *Main:* Node.js, [The event loop](https://nodejs.org/learn/asynchronous-work/event-loop-timers-and-nexttick), "Event Loop Explained" only
- *Extra:* javascript.info, [Fetch: Abort](https://javascript.info/fetch-abort)

**Move on when you can answer**
1. What can the program do while one function is waiting at `await`?
2. Why would a long calculation stop other messages from being handled?
3. What happens when an awaited Promise is rejected inside `try`?

---

# Part B: follow one message

## 5. Networking
| Term | Meaning |
|---|---|
| Client and server | A client starts a connection. A server waits for connections. |
| IP address and port | The address identifies a computer. The port identifies a program on it. |
| `127.0.0.1` | An address that always means "this computer". |
| Protocol | Rules for the format and order of messages between programs. |
| JSON | A text format for structured data: `{"id": "1"}`. |
| HTTP | A protocol in which a client sends a request and receives a response. |
| WebSocket | A connection that stays open so both sides can send messages at any time. |
| Idempotency key | A unique value sent with a request, so that retrying it doesn't perform the action twice. |

**In OpenClaw**
- By default, the Gateway listens at `127.0.0.1:18789` and uses WebSocket.
- Every message has one of [three formats](https://github.com/openclaw/openclaw/blob/6e094c66cb281a5423f7c54595ab8e9e07cadae6/packages/gateway-protocol/src/schema/frames.ts#L201):

| Type | Meaning | Main fields |
|---|---|---|
| `req` | Client asks for something | `id`, `method`, `params` |
| `res` | Gateway answers | the same `id`, `ok`, and `payload` or `error` |
| `event` | Gateway reports something | `event`, `payload` |

- The matching `id` connects each answer to its request, because several can be in progress together.
- WebSocket suits this because the Gateway must send progress without being asked each time. *(inference)*
- [`handleGatewayRequest`](https://github.com/openclaw/openclaw/blob/6e094c66cb281a5423f7c54595ab8e9e07cadae6/src/gateway/server-methods.ts#L288) uses `method` to choose which code runs.

**Resources**
- *Main:* MDN, [How the web works](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Web_standards/How_the_web_works), [Working with JSON](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/JSON)
- *Main:* javascript.info, [WebSocket](https://javascript.info/websocket)
- *Main:* OpenClaw, [Gateway architecture](https://github.com/openclaw/openclaw/blob/6e094c66cb281a5423f7c54595ab8e9e07cadae6/docs/concepts/architecture.md)
- *Extra:* MDN, [Overview of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview)

**Move on when you can answer**
1. What do the two parts of `127.0.0.1:18789` identify?
2. Why does a response repeat the request's `id`?
3. Why do `send` and `agent` requests need an idempotency key?

## 6. Access control
| Term | Meaning |
|---|---|
| Authentication | Checking who is connecting. |
| Authorization | Checking what they are allowed to do. |
| Token | A secret value sent to prove access. |
| Key pair | A private key that is kept secret and a public key that can be shared. |
| Digital signature | Data created with a private key. Anyone with the public key can check it. |
| Nonce | A value used once, so an old signed message can't be reused. |

**In OpenClaw**
- Connecting devices sign a nonce sent by the Gateway. New devices need **pairing**, which means approval; direct connections from the same computer can be approved automatically.
- By default, unknown people who message the assistant receive a pairing code. Their message is not processed until you approve it.
- See [`authorizeGatewayConnectDevice`](https://github.com/openclaw/openclaw/blob/6e094c66cb281a5423f7c54595ab8e9e07cadae6/src/gateway/server/ws-connection/connect-device-pairing.ts#L74).

**Resources**
- *Main:* MDN, [Public-key cryptography](https://developer.mozilla.org/en-US/docs/Glossary/Public-key_cryptography), [Signature](https://developer.mozilla.org/en-US/docs/Glossary/Signature/Security)
- *Main:* OpenClaw, [Pairing](https://github.com/openclaw/openclaw/blob/6e094c66cb281a5423f7c54595ab8e9e07cadae6/docs/channels/pairing.md)
- *Extra:* OWASP, [Authentication cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)

**Move on when you can answer**
1. What is the difference between authentication and authorization?
2. What attack does a nonce prevent?

## 7. Channels and sessions
| Term | Meaning |
|---|---|
| API | The operations one program offers to another, with their inputs and outputs. |
| Polling | A client repeatedly asks whether new data exists. |
| Webhook | A service sends an HTTP request to your program when something happens. |
| Adapter | Code that converts one interface or data format into another. |
| Deduplication | Detecting and ignoring a repeated message. |
| Session | One conversation and its history. |

**In OpenClaw**
- A **channel** is a plugin that connects a chat app. The [Telegram channel](https://github.com/openclaw/openclaw/tree/6e094c66cb281a5423f7c54595ab8e9e07cadae6/extensions/telegram) uses long polling by default: each request stays open until data arrives or a time limit passes.
- [Deduplication](https://github.com/openclaw/openclaw/blob/6e094c66cb281a5423f7c54595ab8e9e07cadae6/src/auto-reply/reply/inbound-dedupe.ts#L12) remembers up to 5,000 messages for 20 minutes.
- [`resolveAgentRoute`](https://github.com/openclaw/openclaw/blob/6e094c66cb281a5423f7c54595ab8e9e07cadae6/src/routing/resolve-route.ts#L462) chooses which agent receives the message.
- [`buildAgentPeerSessionKey`](https://github.com/openclaw/openclaw/blob/6e094c66cb281a5423f7c54595ab8e9e07cadae6/src/routing/session-key.ts#L177) builds the **session key**, the text that identifies the conversation. A group's key has the form `agent:<agent>:<channel>:group:<group id>`.
- **Risk:** by default all direct messages share one session. If several people use the assistant, they share its context unless `dmScope` is changed.

**Resources**
- *Main:* MDN, [Introduction to web APIs](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Client-side_APIs/Introduction), "What are APIs?" only
- *Main:* OpenClaw, [Messages](https://github.com/openclaw/openclaw/blob/6e094c66cb281a5423f7c54595ab8e9e07cadae6/docs/concepts/messages.md), [Sessions](https://github.com/openclaw/openclaw/blob/6e094c66cb281a5423f7c54595ab8e9e07cadae6/docs/concepts/session.md)
- *Extra:* OpenClaw, [Telegram transports](https://github.com/openclaw/openclaw/blob/6e094c66cb281a5423f7c54595ab8e9e07cadae6/docs/channels/telegram/transports.md)

**Move on when you can answer**
1. How do polling and webhooks differ in who starts the request?
2. Why do two groups get different session keys?
3. When is the default direct-message setting unsafe?

## 8. Queues
| Term | Meaning |
|---|---|
| Queue | A list of waiting work. Usually, the item added first is taken first. |
| Concurrency | Several tasks are in progress during the same period. |
| Concurrency limit | The maximum number of tasks allowed to run at once. |
| Race condition | A bug where the result depends on which task happens to finish first. |
| Debounce | Waiting for a short quiet period before acting, so several quick inputs become one. |

**In OpenClaw, two separate rules apply**
1. **One turn per session.** Otherwise two runs could change the same history at once. See [`admitReplyTurn`](https://github.com/openclaw/openclaw/blob/6e094c66cb281a5423f7c54595ab8e9e07cadae6/src/auto-reply/reply/reply-turn-admission.ts#L67).
2. **A limit across sessions.** Work goes into named queues called **lanes**. By default, 8 turns or 4 × the available CPU parallelism can run at once, whichever is larger.

**A message that arrives during a run follows the queue mode**

| Mode | What happens |
|---|---|
| `steer` (usual default) | It is added to the current run at the next step |
| `followup` | It runs as its own turn afterwards |
| `collect` | Compatible waiting messages are combined into one turn |
| `interrupt` | The current run stops and the newest message runs |

**Resources**
- *Main:* Wikipedia, [Race condition](https://en.wikipedia.org/wiki/Race_condition), the introduction and "In software"
- *Main:* OpenClaw, [Command queue](https://github.com/openclaw/openclaw/blob/6e094c66cb281a5423f7c54595ab8e9e07cadae6/docs/concepts/queue.md), up to "Configure"
- *Extra:* Node.js, [Don't block the event loop](https://nodejs.org/learn/asynchronous-work/dont-block-the-event-loop)

**Move on when you can answer**
1. What could go wrong if two turns ran in one session?
2. If a lane's limit is 2 and 5 tasks arrive, what happens?
3. How do `steer` and `followup` differ?

**Full lesson:** [How a lane works](lessons/08-queues.md)

## 9. Language models
| Term | Meaning |
|---|---|
| Large language model (LLM) | A model that generates text by repeatedly predicting the next token. |
| Token | A unit of text the model processes, often part of a word. |
| Prompt | All the input sent to the model. |
| System prompt | Instructions that define the assistant's role and rules. |
| Context window | The maximum number of tokens the model can handle in one request. |
| Streaming | Receiving the output in parts as it is generated. |
| Provider | A company or program that runs the model and offers an API. |

**In OpenClaw**
- [`buildAgentSystemPrompt`](https://github.com/openclaw/openclaw/blob/6e094c66cb281a5423f7c54595ab8e9e07cadae6/src/agents/system-prompt.ts#L736) builds the system prompt.
- The [context engine](https://github.com/openclaw/openclaw/blob/6e094c66cb281a5423f7c54595ab8e9e07cadae6/src/context-engine/types.ts#L253) decides which messages the model receives. `assemble` selects them and `compact` shortens old history.
- **Compaction** replaces older messages with a summary in what the model sees. The full conversation stays saved, but the summary can lose details.
- [`runWithModelFallback`](https://github.com/openclaw/openclaw/blob/6e094c66cb281a5423f7c54595ab8e9e07cadae6/src/agents/model-fallback-runner.ts#L93) handles model failures. OpenClaw retries, then tries another account, then another configured model.

**Resources**
- *Main:* Google, [Introduction to large language models](https://developers.google.com/machine-learning/crash-course/llm)
- *Main:* Claude docs, [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- *Main:* OpenClaw, [Compaction](https://github.com/openclaw/openclaw/blob/6e094c66cb281a5423f7c54595ab8e9e07cadae6/docs/concepts/compaction.md)
- *Extra:* Claude docs, [Streaming](https://platform.claude.com/docs/en/build-with-claude/streaming)

**Move on when you can answer**
1. Why can't OpenClaw send unlimited history to the model?
2. What is lost and what is kept during compaction?
3. In what order does OpenClaw respond to a model failure?

## 10. Agent loop
| Term | Meaning |
|---|---|
| Tool | A function the model may request, such as reading a file. |
| Tool call | The model's structured request: a tool name and its arguments. The model doesn't run it. |
| Schema | A description of the allowed structure of data. It is used to check the arguments. |
| Tool result | The output or error sent back to the model. |
| Agent | A program that calls a model repeatedly, runs its tool calls and returns the results. |

**In OpenClaw,** [`runLoop`](https://github.com/openclaw/openclaw/blob/6e094c66cb281a5423f7c54595ab8e9e07cadae6/packages/agent-core/src/agent-loop.ts#L140) works like this:

```text
repeat while follow-up messages exist:
    repeat while there are tool results or new messages:
        1. add new messages to the context
        2. send the context to the model
        3. run the requested tools
        4. add their results to the context
```

**Trace: "Summarize notes.txt"**

| Step | Action | Added to the context |
|---|---|---|
| 1 | The user's message is added | "Summarize notes.txt" |
| 2 | The model requests `read` for `notes.txt` | The tool call |
| 3 | OpenClaw checks and runs it | The file's text |
| 4 | The model is called again and writes a summary | The final answer |
| 5 | No tool calls or messages remain | The loop ends |

**Before a tool runs,** [`prepareToolCall`](https://github.com/openclaw/openclaw/blob/6e094c66cb281a5423f7c54595ab8e9e07cadae6/packages/agent-core/src/agent-loop.ts#L812) checks that the run wasn't cancelled, the tool exists, its arguments are valid, and no rule blocks it.

**Failures**
- An unknown tool or invalid argument becomes an error result, so the model can correct itself.
- The [repeat guard](https://github.com/openclaw/openclaw/blob/6e094c66cb281a5423f7c54595ab8e9e07cadae6/packages/agent-core/src/tool-repeat-guard.ts#L65) warns the model on the 3rd identical consecutive call and stops the turn on the 20th. Some tools are exempt.

**Resources**
- *Main:* Claude docs, [How tool use works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works)
- *Main:* OpenClaw, [Agent loop](https://github.com/openclaw/openclaw/blob/6e094c66cb281a5423f7c54595ab8e9e07cadae6/docs/concepts/agent-loop.md), up to "Prompt assembly"
- *Extra:* Anthropic, [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- *Extra:* JSON Schema, [Creating your first schema](https://json-schema.org/learn/getting-started-step-by-step)

**Move on when you can answer**
1. Which program runs a tool: the model or OpenClaw?
2. Why is the model called again after a tool finishes?
3. What makes the inner loop stop?
4. Why return an error to the model instead of ending the run?

## 11. Storage
| Term | Meaning |
|---|---|
| Memory (RAM) | Fast storage that is lost when the process stops. |
| Persistence | Saving data so it remains after a restart. |
| Database | Software for storing, searching and updating structured data. |
| Table, row, column | A table stores records as rows. Columns define each record's fields. |
| SQL | A language for reading and changing database data. |
| SQLite | A database that runs inside the program and usually stores data in one file. |
| Transaction | A group of changes that either all succeed or all have no effect. |

**In OpenClaw**
- Each agent's sessions and transcripts are saved in `openclaw-agent.sqlite`. Its tables are defined in [`openclaw-agent-schema.sql`](https://github.com/openclaw/openclaw/blob/6e094c66cb281a5423f7c54595ab8e9e07cadae6/src/state/openclaw-agent-schema.sql).
- Long-term memory is stored separately as Markdown files: `MEMORY.md` for lasting facts and `memory/<date>.md` for daily notes.
- The model doesn't remember earlier sessions by itself. OpenClaw must load the saved text into the context.

**Resources**
- *Main:* [SQLBolt](https://sqlbolt.com/), lessons 1–6
- *Main:* OpenClaw, [Memory overview](https://github.com/openclaw/openclaw/blob/6e094c66cb281a5423f7c54595ab8e9e07cadae6/docs/concepts/memory.md)
- *Extra:* SQLite, [Transactions](https://www.sqlite.org/lang_transaction.html)

**Move on when you can answer**
1. What would be lost on restart if sessions were kept only in RAM?
2. What does a transaction prevent if the program stops halfway through saving?
3. How do a saved transcript and `MEMORY.md` differ?

---

# Part C: safety and extension

## 12. Sandboxing
| Term | Meaning |
|---|---|
| Least privilege | Giving a program only the access it needs. |
| Host | The computer on which the software runs. |
| Container | A process isolated from the host, with its own view of files and processes. |
| Sandbox | A restricted environment that limits what code can access. |
| Prompt injection | Text that tries to make a model follow an attacker's instructions. |

**In OpenClaw, three settings work together**

| Setting | Decides |
|---|---|
| Sandbox | Where tools run |
| Tool policy | Which tools can be used |
| Elevated mode | Whether commands may run outside the sandbox |

- **Sandboxing is off by default**, so tools run on the host. Docker is the default sandbox type once enabled.
- A sandbox limits damage from prompt injection. It does not prevent the injection.
- See [`resolveSandboxContext`](https://github.com/openclaw/openclaw/blob/6e094c66cb281a5423f7c54595ab8e9e07cadae6/src/agents/sandbox/context.ts#L166).

**Resources**
- *Main:* Docker, [What is a container?](https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-a-container/)
- *Main:* OWASP, [Prompt injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)
- *Main:* OpenClaw, [Sandbox, tool policy and elevated mode](https://github.com/openclaw/openclaw/blob/6e094c66cb281a5423f7c54595ab8e9e07cadae6/docs/gateway/sandbox-vs-tool-policy-vs-elevated.md)

**Move on when you can answer**
1. Why is a web page read by the agent a possible security risk?
2. What does the sandbox control that tool policy doesn't?

## 13. Plugins
| Term | Meaning |
|---|---|
| Interface | The functions and data a component must provide, without saying how they work inside. |
| Plugin | Code added to a program without changing its core. |
| Registry | A structure that records available components so other code can find them. |
| Manifest | A file describing a plugin before its code is loaded. |
| Hook | A point where the program calls functions registered by plugins. |

**In OpenClaw**
1. Each plugin has a manifest. Example: [Telegram's `openclaw.plugin.json`](https://github.com/openclaw/openclaw/blob/6e094c66cb281a5423f7c54595ab8e9e07cadae6/extensions/telegram/openclaw.plugin.json).
2. [`loadOpenClawPlugins`](https://github.com/openclaw/openclaw/blob/6e094c66cb281a5423f7c54595ab8e9e07cadae6/src/plugins/loader-runtime-load.ts#L204) loads plugins and returns a registry.
3. A plugin registers what it provides, using functions such as `registerChannel` or `registerProvider`.
4. Hooks such as `before_tool_call` let a plugin inspect or block an action.

**Trade-off:** plugins make new integrations possible without changing the core, but shared interfaces become harder to change. *(inference)*

**Resources**
- *Main:* TypeScript Handbook, [Object types](https://www.typescriptlang.org/docs/handbook/2/objects.html), the introduction and "Property Modifiers"
- *Main:* OpenClaw, [Plugin internals](https://github.com/openclaw/openclaw/blob/6e094c66cb281a5423f7c54595ab8e9e07cadae6/docs/plugins/architecture.md), up to "Plugin shapes"
- *Extra:* OpenClaw, [Building plugins](https://github.com/openclaw/openclaw/blob/6e094c66cb281a5423f7c54595ab8e9e07cadae6/docs/plugins/building-plugins.md)

**Move on when you can answer**
1. Why does the core use an interface instead of Telegram-specific code?
2. What can be known from a manifest before loading the plugin?

## 14. Scheduling and subagents
| Term | Meaning |
|---|---|
| Scheduler | Code that starts work at a chosen time. |
| Cron | A common format for repeating schedules. |
| Subagent | An agent started by another agent for part of a task. |

**In OpenClaw**
- [Automations](https://github.com/openclaw/openclaw/blob/6e094c66cb281a5423f7c54595ab8e9e07cadae6/docs/automation/cron-jobs.md) start agent work on a schedule or from an outside event.
- [Subagents](https://github.com/openclaw/openclaw/blob/6e094c66cb281a5423f7c54595ab8e9e07cadae6/docs/tools/subagents.md) run in their own sessions and report back. By default they don't receive the parent's chat history.
- **Trade-off:** subagents can work in parallel, but each uses extra tokens.

**Resources**
- *Main:* the two OpenClaw pages above
- *Extra:* javascript.info, [setTimeout and setInterval](https://javascript.info/settimeout-setinterval)

**Move on when you can answer**
1. Why must a parent give its subagent the information it needs?

## 15. Tests and operation
| Term | Meaning |
|---|---|
| Automated test | Code that runs other code and checks the result. |
| Regression | Something that worked before and is now broken. |
| Log | A record of what a running program did. |
| Configuration | Settings that change behaviour without changing code. |

**In OpenClaw**
- Tests usually sit beside the code. [`command-queue.test.ts`](https://github.com/openclaw/openclaw/blob/6e094c66cb281a5423f7c54595ab8e9e07cadae6/src/process/command-queue.test.ts) tests `command-queue.ts`.
- Test names often state the expected behaviour, which makes them useful for learning.
- [`openclaw doctor`](https://github.com/openclaw/openclaw/blob/6e094c66cb281a5423f7c54595ab8e9e07cadae6/docs/gateway/doctor.md) checks an installation for problems.

**Resources**
- *Main:* javascript.info, [Automated testing](https://javascript.info/testing-mocha)
- *Extra:* Vitest, [Getting started](https://vitest.dev/guide/)

**Move on when you can answer**
1. How can a test help you understand a function?
2. How do a log and a test differ?

---

# Final check
Without looking, explain what happens when someone sends "Summarize notes.txt" in a Telegram group. Include:
1. how the message arrives and duplicates are ignored
2. how the agent and session are chosen
3. when it waits, and why
4. what is sent to the model
5. how the file is read, and what checks happen first
6. what is saved
7. where it could fail, and what OpenClaw does then

If one part is unclear, return to that stage. If you can explain all seven, you understand OpenClaw's main path.

**To design something better,** ask three questions about each stage: what problem does this solve, what does the solution cost, and what other design could solve it?

# What this roadmap leaves out
- The phone and desktop apps, the web interface, voice, and most individual plugins.
- Only stage 8 has a full lesson in this example. The other stages have definitions, code locations and resources.
