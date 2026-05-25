# Branch Strategy

This project follows a simple branch model:

- `main`: stable, demo-ready code only
- `dev`: integration branch for completed features
- `feature/<name>`: individual feature work

## Suggested Workflow
1. Create a feature branch from `dev`.
2. Push incremental commits to your feature branch.
3. Open PR into `dev`.
4. Merge `dev` into `main` only after validation.

## Branch Naming Examples
- `feature/router-agent`
- `feature/email-draft-flow`
- `feature/websocket-logs`
