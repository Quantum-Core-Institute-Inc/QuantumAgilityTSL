# Examples

## Policy evaluation

```bash
python -c '
import json
from policy import evaluate
from pathlib import Path

report = json.loads(Path("reports/example-tls.json").read_text())
policy = json.loads(Path("examples/policy-hybrid-preferred.json").read_text())
print(json.dumps(evaluate(report, policy), indent=2))
'
```

The evaluator remains evidence-first: missing observations produce `unknown`, not failure.
