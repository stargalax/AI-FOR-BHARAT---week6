# Cloud Referee

A scoring-based decision engine that recommends the optimal AWS compute service (Lambda, EC2, or ECS) based on workload characteristics and requirements.

## Features

- **Multi-factor scoring system** evaluating performance, cost, scalability, maintenance, and reliability
- **Weighted scoring algorithm** with configurable priorities
- **Human-readable reasoning engine** explaining *why* one service is recommended over others
- **Cost-over-time estimation** showing how AWS Lambda, EC2, and ECS costs evolve with usage duration
- **Visual trade-off analysis** using charts to compare services over time
- **Agent steering approach** that helps users choose, not just consume information
- **Extensible architecture** for adding new services, criteria, or cost models


## Quick Start

### Basic Usage

```bash
# Interactive mode
python decision_engine_cli.py

# Using JSON configuration
python decision_engine_cli.py -j requirements.json

# Create sample configuration
python decision_engine_cli.py --sample
```

### Programmatic Usage

```python
from aws_decision_engine import AWSDecisionEngine, WorkloadRequirements

# Define your workload
requirements = WorkloadRequirements(
    execution_time_minutes=2.0,
    memory_mb=512,
    cpu_intensive=False,
    stateful=False,
    concurrent_requests=100,
    predictable_traffic=False,
    startup_time_sensitive=True,
    cost_priority=8,
    maintenance_preference=9,
    scaling_requirements="moderate"
)

# Get recommendation
engine = AWSDecisionEngine()
recommendation = engine.recommend_service(requirements)

print(f"Recommended: {recommendation['recommended_service']}")
print(f"Confidence: {recommendation['confidence_score']}/100")
```

## Scoring Criteria

### Lambda Scoring
- **Performance**: Favors short execution times (<15 min), low memory, non-CPU intensive
- **Cost**: Excellent for sporadic, unpredictable workloads
- **Scalability**: Automatic scaling with high concurrency support
- **Maintenance**: Minimal (serverless)
- **Reliability**: High, but penalized for stateful requirements

### EC2 Scoring  
- **Performance**: Favors CPU-intensive, high-memory, long-running workloads
- **Cost**: Good for predictable, sustained workloads
- **Scalability**: Manual/auto-scaling groups (moderate flexibility)
- **Maintenance**: Requires infrastructure management
- **Reliability**: Depends on configuration

### ECS Scoring
- **Performance**: Balanced for containerized workloads
- **Cost**: Efficient for medium-duration, moderate-concurrency workloads  
- **Scalability**: Excellent auto-scaling capabilities
- **Maintenance**: Moderate (managed containers)
- **Reliability**: High with proper configuration

## Cost Over Time Estimation

In addition to static scoring, Cloud Referee models how **relative costs change over time** for each AWS compute option.

Instead of returning a single cost number, the engine estimates costs across multiple time horizons (e.g., 1, 6, 12, 24 hours). This allows users to understand long-term trade-offs, such as:

- Lambda being cost-effective for short, bursty workloads
- EC2 offering predictable, linear cost growth for long-running jobs
- ECS acting as a middle ground between serverless and VM-based pricing

### Cost Model Disclaimer

The cost calculations are:
- **Illustrative and relative**, not real AWS pricing
- Designed for **comparative reasoning**, not billing estimation
- Deterministic and safe for visualization

This ensures users focus on *decision-making*, not price accuracy.
## Visualization & UI

Cloud Referee includes a lightweight web-based UI that allows users to:

- Enter workload characteristics interactively
- View the recommended AWS service with confidence score
- Read clear, structured reasoning behind the decision
- Visualize **cost growth over time** using a line chart

The cost-over-time chart compares Lambda, EC2, and ECS across increasing time durations, making trade-offs immediately visible.

This visual layer reinforces the goal of **agent steering**, helping users understand how decisions change as constraints evolve.
## Agent Steering Philosophy

Cloud Referee is intentionally designed as a *decision guide*, not an answer engine.

Instead of returning a single “correct” choice, it:
- Preserves comparative scores across services
- Explains trade-offs in natural language
- Shows how cost behavior changes over time
- Encourages informed user choice

This aligns with the “Referee” pattern, where the agent helps users navigate complex technical decisions rather than passively consuming information.

## Configuration

### Workload Requirements

| Parameter | Type | Description |
|-----------|------|-------------|
| `execution_time_minutes` | float | Expected runtime in minutes |
| `memory_mb` | int | Memory requirements in MB |
| `cpu_intensive` | bool | Whether workload is CPU-heavy |
| `stateful` | bool | Requires persistent state |
| `concurrent_requests` | int | Expected concurrent load |
| `predictable_traffic` | bool | Traffic pattern predictability |
| `startup_time_sensitive` | bool | Cold start sensitivity |
| `cost_priority` | int | Cost importance (1-10 scale) |
| `maintenance_preference` | int | Maintenance preference (1-10, 10=minimal) |
| `scaling_requirements` | str | "none", "moderate", or "aggressive" |

### Scoring Weights

Default weights (configurable in code):
- Performance: 25%
- Cost: 25%  
- Scalability: 20%
- Maintenance: 15%
- Reliability: 15%

## Example Scenarios

### API Gateway Backend
```json
{
  "execution_time_minutes": 0.5,
  "memory_mb": 512,
  "cpu_intensive": false,
  "stateful": false,
  "concurrent_requests": 100,
  "predictable_traffic": false,
  "startup_time_sensitive": true,
  "cost_priority": 8,
  "maintenance_preference": 9,
  "scaling_requirements": "moderate"
}
```
**Recommendation**: Lambda (serverless, pay-per-use, minimal maintenance)

### Machine Learning Training
```json
{
  "execution_time_minutes": 180,
  "memory_mb": 16384,
  "cpu_intensive": true,
  "stateful": true,
  "concurrent_requests": 1,
  "predictable_traffic": true,
  "startup_time_sensitive": false,
  "cost_priority": 6,
  "maintenance_preference": 5,
  "scaling_requirements": "none"
}
```
**Recommendation**: EC2 (dedicated compute, persistent storage, long-running)

### Microservice Application  
```json
{
  "execution_time_minutes": 30,
  "memory_mb": 2048,
  "cpu_intensive": false,
  "stateful": false,
  "concurrent_requests": 500,
  "predictable_traffic": true,
  "startup_time_sensitive": true,
  "cost_priority": 7,
  "maintenance_preference": 7,
  "scaling_requirements": "aggressive"
}
```
**Recommendation**: ECS (container orchestration, excellent scaling)

## Extending the Engine

### Adding New Services
1. Add service to `AWSService` enum
2. Implement scoring method following the pattern
3. Update `recommend_service()` method
4. Add reasoning logic

### Customizing Weights
Modify the `scoring_weights` dictionary in `AWSDecisionEngine.__init__()`

### Adding Criteria
1. Extend `WorkloadRequirements` dataclass
2. Update scoring methods to include new criteria
3. Adjust weights as needed

## License

MIT License - see LICENSE file for details

``` generated by kiro ```
