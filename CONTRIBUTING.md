# Working together

Use the shared GitHub project to keep everyone's changes in one place. Keep it private while the team develops it.

## Make one change at a time

1. Agree on a task, who will do it and who will check it. A GitHub **issue** is a saved task note.
2. Make a **branch**, meaning a separate working version. Until the current setup changes are accepted, start from `team/standalone-foundation`. After that, start from an up-to-date `main`.
3. Make the change and run the relevant checks. For the standard code checks, open the project menu and choose **2**.
4. Open a **pull request**, meaning a request for the team to review your changes. Explain what changed and what you checked.
5. Ask another teammate to review before **merging**, which adds the change to the shared version.

GitHub can require reviews using repository rules. This project has not configured those rules for the team.

## Avoid changing each other's work

Agree before editing files another teammate is actively changing. If you change the question format, tell the person working on the code that reads it.

Discuss changes to the final test rules before using them. Do not adjust protections using answers from the final test and then present the same test as an independent check.

Keep original answer records unchanged. Put marking decisions in a separate file linked to the answers. Explain what each teammate actually contributed and credit any adapted material.

## What to share

Share code, small made-up question files, instructions and reviewed results. Keep passwords, private information, downloaded AI models and computer-specific setup files out of GitHub.

Files under `results/runs/` are not uploaded automatically. Review them before deliberately sharing them. A teammate should be able to follow a chart back to the answers used to make it.

## Before accepting a change

- Does it do what the task says?
- Are instructions clear for someone opening the project for the first time?
- Did relevant code checks pass?
- Are actual findings clearly separated from plans?
- Can someone find the answers behind any claimed result?
- Has another teammate reviewed it?
