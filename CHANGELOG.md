# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Changed

- **2026-12-30**: Removed Claude/Anthropic tooling and configuration due to Anthropic's ethical violations, and migrated the repository to vendor-neutral `AGENTS.md`, `.agents/`, and `.codex/` configuration for Antigravity and OpenAI Codex with other cloud LLM providers exclusively.

### Removed

- **2026-12-30**: Removed `.claude/` (including legacy `.claude/commands/`, `.claude/skills/`, and `.claude/worktrees/`) and `.mcp.json`.
