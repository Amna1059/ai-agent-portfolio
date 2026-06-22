# AI Agent — Web Search + Calculator

A ReAct (Reasoning + Acting) AI agent built with LangGraph and Google Gemini that autonomously decides which tool to use to answer a question.

## How it works

The agent follows a think → act → think loop:

1. **Agent Node** — Gemini reads the question and decides what to do
2. **Tools Node** — runs whichever tool Gemini picked
3. **Loop** — repeats until Gemini has enough info to answer
4. **End** — returns the final grounded answer

## Tools

- **Web Search** (Tavily) — searches the internet for real, current information
- **Calculator** — performs accurate math without the LLM guessing

## Example

**Question:** "What is the GDP of Pakistan in 2025 multiplied by 2?"

**Agent flow:**
1. Searches web → finds Pakistan GDP 2025 figures
2. Calculates → multiplies by 2
3. Returns grounded answer with sources

## Tech Stack
Python · LangGraph · LangChain · Google Gemini · Tavily Search API

## Architecture