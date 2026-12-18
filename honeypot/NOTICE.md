# Attribution and distribution boundaries

This package's original instructions, templates, examples, helper and tests are MIT licensed. It vendors no honeypot engine, community skill, third-party dependency, raw upstream clone or binary. Links and configuration-key usage do not grant ownership of those projects or imply their endorsement.

Research and compatible configuration refer to:

- Thinkst OpenCanary: BSD-3-Clause; preserve upstream notices for redistributed code/binaries.
- Thinkst Canarytokens: GPLv3 **with project-specific clarifications/exceptions**, not plain unmodified GPL. Review its full LICENSE before copying or redistributing components. Deployment repository and container dependencies have their own terms.
- Cowrie: BSD-3-Clause main license with per-file REUSE/LICENSES material.
- Deutsche Telekom Security T-Pot: GPL-3.0 with separately licensed components, including Elastic.
- Beelzebub: GPL-3.0.
- Mukul Kumar's Anthropic-Cybersecurity-Skills: Apache-2.0 in inspected root/entries; used as audited research input, with no copied scripts/text.
- Claude Code, Codex and Agent Skills documentation: consulted for current packaging; their brands and documentation retain their owners' rights.

Exact upstream license URLs and observed revisions appear in [server-research.md](references/server-research.md), [token-ai-research.md](references/token-ai-research.md), and [community-audit.md](references/community-audit.md). Installing dependencies later does not relicense them under this MIT file. Preserve any relevant source, attribution and redistribution obligations for the actual materials you reuse.

## This combined edition

This `honeypot` skill combines two upstream works:

- **[christianjohnston-ai/honeypot](https://github.com/christianjohnston-ai/honeypot)** (`honeypot-setup`, MIT, Copyright (c) 2026 Honeypot Setup skill contributors): the setup engine, routes, templates, helper, tests and research. Changes in this edition: renamed to `honeypot`, added the bait-API-key route (`references/route-bait-key.md`), the library route (`references/route-library.md`), `scripts/library.py` and `tests/test_library.py`, and updated `SKILL.md`, `README.md`, `agents/openai.yaml` and `references/examples.md` to match. Runtime identifiers (state paths, container labels, user agent) keep their original `honeypot-setup` names so existing deployments still match.
- **[paralax/awesome-honeypots](https://github.com/paralax/awesome-honeypots)** (The Artistic License 2.0, Copyright (c) 2015-2024 jose nazario): the source of `library/honeypots.json`. See [library/README.md](library/README.md) for what was changed. That file remains under the Artistic License 2.0 ([library/LICENSE-Artistic-2.0.txt](library/LICENSE-Artistic-2.0.txt)); the MIT license of this package does not apply to it.

Neither upstream project endorses this edition.
