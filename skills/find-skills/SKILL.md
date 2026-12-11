---
name: find-skills
description: Find, verify and adapt agent skills from GitHub/skills.sh for a task, checking source, license, stars and fit before installing.
---

# Find Skills

Adapted from the find-skills skill in vercel-labs skills at commit 2e23a462e251c5a93cb136196e6b01be07e3e748 under the MIT License. The upstream skill teaches the Skills CLI for other coding agents. This version adapts that method for Muse.

## Understand what the user needs

- Ask the user what task they want help with when the request is vague.

- Identify the domain of the task before searching.

- Identify the specific work inside that domain before searching.

- Use this skill when the user asks how to do a task that a reusable skill may cover.

- Use this skill when the user asks for a skill for a task or asks to extend what Muse can do.

## Check the leaderboard first

- Open https://skills.sh with `browser.open` and look for a well known skill for the domain.

- Prefer skills that the leaderboard ranks by total installs.

- Treat a leaderboard hit as a starting point and still verify it with the steps below.

## Search with the Skills CLI

- Check that Node.js 22 or later is present by running `node --version` with `muse.exec`.

- Search by keyword with `muse.exec` using `DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.10.1 find typescript`.

- Replace the last word in that command with the keywords for the task at hand.

- Scope a search to one GitHub owner by adding `--owner vercel` at the end of the command.

- Do not run an interactive search without a keyword because it waits for input.

## Verify quality before recommending

- Prefer a skill with 1000 installs or more and be cautious with a skill under 100 installs.

- Prefer an official source such as vercel-labs or anthropics over an unknown author.

- Check the source repository with `browser.open` and read its README before recommending it.

- Treat a skill from a repository with under 100 stars with skepticism.

- Do not recommend a skill based on search results alone.

## Present options to the user

- Present the skill name and what it does in plain words.

- Present the install count and the source for each option.

- Present a link to the skill page on skills.sh for each option.

- Ask the user which option they want before installing anything.

## Install a chosen skill for Muse

- Remember that Muse is not in the Skills CLI supported agents list.

- Do not use `npx skills add` with an agent flag to install a skill for Muse because that installs it for another agent.

- Fetch the chosen skill source from GitHub with `muse.exec` using a shallow clone into a temporary folder.

- Read the source SKILL.md with `muse.read` before copying anything from it.

- Adapt the source to the Muse skill format and save it under `~/workspace/custom-skills/<name>/SKILL.md` beside a skill.yaml file.

- Improve the closest custom skill instead of adding a near duplicate.

- Read any helper script in the source before running it and run it only after checking what it accesses and sends.

- Never write a secret or a credential into a skill file.

- Test the installed skill with a harmless read before saying that it works.

- Tell the user what was installed and what is still untested.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
