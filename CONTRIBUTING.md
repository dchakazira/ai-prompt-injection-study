# Working together

Use GitHub issues to define work, branches to make changes and pull requests to review them. The shared repository should start private. Exact contributor names and handles will be added later.

## Everyday workflow

1. Choose or create an issue with a goal, scope, owner, reviewer and acceptance evidence.
2. Update your local `main`, then create a short branch such as `feature/runner-logging` or `docs/threat-model`.
3. Make a focused change and run checks relevant to it.
4. Open a pull request linked to the issue. Describe what changed and show validation evidence.
5. Have another teammate review before merging. Resolve comments and avoid direct changes to shared frozen evidence.

Configure branch protection or repository rules to require review and checks where available for the account. These settings are recommendations; they have not been configured by this starter.

## Avoid conflicting changes

- One primary owner per issue; agree before changing another person's active files.
- Keep case-format changes coordinated with runner and metric changes.
- Discuss protocol changes in an issue before applying them to final evaluation.
- Keep experiment logs append-only and human labels separate. Do not edit evidence to improve results.
- Preserve attribution and state each contributor's actual work in the final project.

## What belongs in Git

Commit source, small synthetic datasets, configuration without credentials, documentation, tests and reviewed compact evidence. Keep environments, model weights, credentials and private data out. The initial `.gitignore` excludes raw runs; agree a reviewed sharing method before distributing those logs to the team. A teammate must be able to reproduce any published chart from the corresponding authorized evidence.

## Pull request checks

- Does the change match the issue and preserve baseline/defended comparability?
- Are new behaviors checked with meaningful cases, including failures?
- Are documentation and setup commands accurate for what was actually verified?
- Are results clearly distinguished from plans, and free of invented numbers?
- Are confidential or personal data excluded?
