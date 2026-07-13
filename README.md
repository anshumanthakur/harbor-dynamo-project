This task reads `/app/access.log` and writes a JSON summary report to `/app/report.json`.

Prerequisites: Docker, Python 3.11+, `uv`, Harbor.

Commands:
```bash
cd log-report
harbor run -p . --agent oracle
harbor run -p . --agent nop
```

Expected results:
- oracle reward 1.0
- nop reward 0.0
