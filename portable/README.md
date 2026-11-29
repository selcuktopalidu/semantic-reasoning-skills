# Using the skills in assistants without Agent Skills support

Every skill has two files here, generated from `skills/<name>/` by `tools/build.py`:

- `instructions.md` — the skill's instructions, under 8,000 characters, for an assistant's instructions or system-prompt field;
- `knowledge.md` — all of the skill's reference files in one document, to upload as a knowledge file or paste after the instructions.

The instructions refer to files such as `references/graph-spec.md`; in `knowledge.md` each file is a section headed `# File: references/graph-spec.md`, and the instructions tell the assistant to look there.

## Custom GPTs (ChatGPT)

Create a GPT, paste `instructions.md` into *Instructions*, upload `knowledge.md` under *Knowledge*, and enable code interpretation if you want the checker: then also upload `skills/<name>/scripts/rgraph.py` as a knowledge file. Where your ChatGPT plan offers Skills, uploading `dist/<name>.zip` as a skill is simpler.

## Gemini Gems

Create a Gem, paste `instructions.md` into its instructions, and add `knowledge.md` as a file.

## Microsoft Copilot agents, Le Chat agents and similar builders

Paste `instructions.md` into the instructions field and attach `knowledge.md` as a knowledge source.

## Local and self-hosted models (Ollama, LM Studio, Open WebUI, llama.cpp)

Use `instructions.md` as the system prompt and add `knowledge.md` as a document or as a second system message. Smaller models follow the output format more reliably if you also paste the example page for the skill from `examples/`.

## Any chat window

Paste `instructions.md` as your first message, then `knowledge.md`, then your question.

Do not edit these files by hand: change the skill and run `python tools/build.py`.
