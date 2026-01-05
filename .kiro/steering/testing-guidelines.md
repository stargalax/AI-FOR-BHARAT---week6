---
inclusion: manual
---

# Testing Guidelines for AWS Decision Engine

## Test Scenarios to Validate

### Lambda Recommendations
- Short execution times (< 5 minutes)
- Low memory requirements (< 1GB)
- Unpredictable traffic patterns
- High maintenance preference (serverless)
- Startup time sensitive workloads

### EC2 Recommendations  
- Long-running workloads (> 30 minutes)
- High memory/CPU requirements
- Predictable traffic patterns
- Stateful applications
- Cost-sensitive sustained workloads

### ECS Recommendations
- Medium duration workloads (5-30 minutes)
- Containerized applications
- Aggressive scaling requirements
- Balanced cost/maintenance preferences

## Validation Checklist
- [ ] Scoring ranges are 0-100 for all services
- [ ] Confidence scores are calculated correctly
- [ ] JSON configuration parsing works
- [ ] CLI interactive mode functions properly
- [ ] Edge cases handle gracefully (extreme values)
- [ ] Reasoning explanations are clear and accurate

## Sample Test Commands
```bash
# Test with sample configurations
python decision_cli.py --sample
python decision_cli.py -j sample_config.json

# Interactive testing
python decision_cli.py
```