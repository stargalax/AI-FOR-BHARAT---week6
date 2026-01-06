#!/usr/bin/env python3
"""
AWS Service Decision Engine
A scoring-based system to recommend the best AWS compute service (Lambda, EC2, ECS)
based on workload characteristics and requirements.
"""

from dataclasses import dataclass
from typing import Dict, List, Tuple
from enum import Enum
import json


class AWSService(Enum):
    LAMBDA = "lambda"
    EC2 = "ec2"
    ECS = "ecs"


@dataclass
class WorkloadRequirements:
    """Define workload characteristics for scoring"""
    execution_time_minutes: float  # Expected runtime
    memory_mb: int  # Memory requirements
    cpu_intensive: bool  # CPU-heavy workload
    stateful: bool  # Requires persistent state
    concurrent_requests: int  # Expected concurrent load
    predictable_traffic: bool  # Traffic patterns
    startup_time_sensitive: bool  # Cold start sensitivity
    cost_priority: int  # 1-10 scale (10 = cost is critical)
    maintenance_preference: int  # 1-10 scale (10 = minimal maintenance preferred)
    scaling_requirements: str  # "none", "moderate", "aggressive"


class AWSDecisionEngine:
    """Scoring engine to recommend optimal AWS compute service"""
    
    def __init__(self):
        self.scoring_weights = {
            'performance': 0.25,
            'cost': 0.25,
            'scalability': 0.20,
            'maintenance': 0.15,
            'reliability': 0.15
        }
    
    def calculate_lambda_score(self, req: WorkloadRequirements) -> Dict[str, float]:
        """Calculate Lambda suitability score"""
        scores = {}
        
        # Performance scoring
        perf_score = 0
        if req.execution_time_minutes <= 15:  # Lambda limit
            perf_score += 30
        if req.memory_mb <= 10240:  # Lambda limit
            perf_score += 20
        if not req.cpu_intensive:
            perf_score += 25
        if not req.startup_time_sensitive:
            perf_score += 25
        scores['performance'] = min(perf_score, 100)
        
        # Cost scoring (Lambda excels for sporadic workloads)
        cost_score = 0
        if not req.predictable_traffic:
            cost_score += 40
        if req.concurrent_requests < 1000:
            cost_score += 30
        if req.execution_time_minutes < 5:
            cost_score += 30
        scores['cost'] = min(cost_score, 100)
        
        # Scalability (excellent auto-scaling)
        scale_score = 90 if req.scaling_requirements in ["moderate", "aggressive"] else 60
        scores['scalability'] = scale_score
        
        # Maintenance (serverless = minimal maintenance)
        scores['maintenance'] = 95
        
        # Reliability (managed service)
        reliability_score = 85
        if req.stateful:
            reliability_score -= 30  # Lambda is stateless
        scores['reliability'] = max(reliability_score, 0)
        
        return scores
    
    def calculate_ec2_score(self, req: WorkloadRequirements) -> Dict[str, float]:
        """Calculate EC2 suitability score"""
        scores = {}
        
        # Performance scoring
        perf_score = 0
        if req.cpu_intensive:
            perf_score += 35
        if req.memory_mb > 10240:
            perf_score += 25
        if req.execution_time_minutes > 15:
            perf_score += 25
        if req.stateful:
            perf_score += 15
        scores['performance'] = min(perf_score, 100)
        
        # Cost scoring (good for predictable, long-running workloads)
        cost_score = 0
        if req.predictable_traffic:
            cost_score += 40
        if req.execution_time_minutes > 60:
            cost_score += 35
        if req.concurrent_requests > 100:
            cost_score += 25
        scores['cost'] = min(cost_score, 100)
        
        # Scalability (manual/auto-scaling groups)
        scale_score = 70
        if req.scaling_requirements == "none":
            scale_score = 90
        elif req.scaling_requirements == "aggressive":
            scale_score = 50
        scores['scalability'] = scale_score
        
        # Maintenance (requires more management)
        scores['maintenance'] = 40
        
        # Reliability (depends on configuration)
        scores['reliability'] = 75
        
        return scores
    
    def calculate_ecs_score(self, req: WorkloadRequirements) -> Dict[str, float]:
        """Calculate ECS suitability score"""
        scores = {}
        
        # Performance scoring
        perf_score = 0
        if req.cpu_intensive:
            perf_score += 30
        if req.memory_mb > 512:
            perf_score += 25
        if req.execution_time_minutes > 5:
            perf_score += 25
        if req.concurrent_requests > 50:
            perf_score += 20
        scores['performance'] = min(perf_score, 100)
        
        # Cost scoring (balanced for containerized workloads)
        cost_score = 0
        if req.predictable_traffic:
            cost_score += 30
        if 5 < req.execution_time_minutes < 120:
            cost_score += 35
        if 10 < req.concurrent_requests < 5000:
            cost_score += 35
        scores['cost'] = min(cost_score, 100)
        
        # Scalability (excellent with auto-scaling)
        scale_score = 85
        if req.scaling_requirements == "aggressive":
            scale_score = 95
        scores['scalability'] = scale_score
        
        # Maintenance (moderate - containerized but managed)
        scores['maintenance'] = 70
        
        # Reliability (high with proper configuration)
        reliability_score = 85
        if not req.stateful:
            reliability_score += 10  # Stateless containers are more reliable
        scores['reliability'] = min(reliability_score, 100)
        
        return scores
    
    def calculate_weighted_score(self, service_scores: Dict[str, float]) -> float:
        """Calculate final weighted score for a service"""
        total_score = 0
        for category, score in service_scores.items():
            weight = self.scoring_weights.get(category, 0)
            total_score += score * weight
        return round(total_score, 2)
    
    def recommend_service(self, requirements: WorkloadRequirements) -> Dict:
        """Main method to get service recommendation"""
        
        # Calculate scores for each service
        lambda_scores = self.calculate_lambda_score(requirements)
        ec2_scores = self.calculate_ec2_score(requirements)
        ecs_scores = self.calculate_ecs_score(requirements)
        
        # Calculate weighted totals
        results = {
            AWSService.LAMBDA.value: {
                'scores': lambda_scores,
                'total_score': self.calculate_weighted_score(lambda_scores)
            },
            AWSService.EC2.value: {
                'scores': ec2_scores,
                'total_score': self.calculate_weighted_score(ec2_scores)
            },
            AWSService.ECS.value: {
                'scores': ecs_scores,
                'total_score': self.calculate_weighted_score(ecs_scores)
            }
        }
        
        # Find the best service
        best_service = max(results.keys(), key=lambda k: results[k]['total_score'])
        
        # Generate recommendation
        recommendation = {
            'recommended_service': best_service,
            'confidence_score': results[best_service]['total_score'],
            'all_scores': results,
            'reasoning': self._generate_reasoning(best_service, results, requirements),
            'cost_over_time': self.estimate_cost_over_time(requirements, [1, 6, 12, 24])
        }
        
        return recommendation
    
    def estimate_cost_over_time(self, requirements: WorkloadRequirements, hours_list: List[int]) -> Dict[str, List[float]]:
        """
        Estimate relative costs for AWS services over time periods.
        
        Args:
            requirements: Workload characteristics for cost modeling
            hours_list: List of time periods in hours to estimate costs for
            
        Returns:
            Dict with 'hours', 'lambda', 'ec2', 'ecs' keys containing cost estimates
            
        Note:
            Uses simplified, relative pricing models for illustration purposes.
            Not actual AWS pricing - for comparative analysis only.
        """
        lambda_costs = []
        ec2_costs = []
        ecs_costs = []
        
        for hours in hours_list:
            # Lambda cost model: Pay-per-execution, scales with usage
            # Assumptions: $0.0001 per execution-minute, favors bursty traffic
            lambda_executions = requirements.concurrent_requests * hours
            if not requirements.predictable_traffic:
                # Bursty traffic - Lambda advantage (50% cost reduction)
                lambda_executions *= 0.5
            lambda_cost = lambda_executions * requirements.execution_time_minutes * 0.0001
            lambda_costs.append(round(lambda_cost, 4))
            
            # EC2 cost model: Fixed hourly rate, cheaper for sustained workloads
            # Assumptions: Base $0.10/hour, scales with memory/CPU requirements
            base_hourly_rate = 0.10
            if requirements.memory_mb > 4096:
                base_hourly_rate *= 2.0
            if requirements.cpu_intensive:
                base_hourly_rate *= 1.5
            ec2_cost = base_hourly_rate * hours
            ec2_costs.append(round(ec2_cost, 4))
            
            # ECS cost model: Hybrid between Lambda and EC2
            # Assumptions: Container overhead + execution costs
            container_overhead = 0.05 * hours  # Base container cost
            execution_cost = (requirements.concurrent_requests * hours * 
                            requirements.execution_time_minutes * 0.00005)
            if requirements.scaling_requirements == "aggressive":
                # Auto-scaling efficiency bonus
                execution_cost *= 0.8
            ecs_cost = container_overhead + execution_cost
            ecs_costs.append(round(ecs_cost, 4))
        
        return {
            "hours": hours_list,
            "lambda": lambda_costs,
            "ec2": ec2_costs,
            "ecs": ecs_costs
        }

    def _generate_reasoning(self, best_service: str, results: Dict, req: WorkloadRequirements) -> str:
        """Generate human-readable reasoning for the recommendation"""
        best_score = results[best_service]['total_score']
        
        reasoning_parts = [f"{best_service.upper()} scored highest ({best_score}/100) because:"]
        
        if best_service == 'lambda':
            if req.execution_time_minutes <= 15:
                reasoning_parts.append("- Execution time fits within Lambda limits")
            if not req.predictable_traffic:
                reasoning_parts.append("- Sporadic traffic patterns favor pay-per-use model")
            if req.maintenance_preference >= 7:
                reasoning_parts.append("- Serverless architecture minimizes maintenance")
        
        elif best_service == 'ec2':
            if req.cpu_intensive:
                reasoning_parts.append("- CPU-intensive workload benefits from dedicated compute")
            if req.stateful:
                reasoning_parts.append("- Stateful requirements need persistent infrastructure")
            if req.execution_time_minutes > 60:
                reasoning_parts.append("- Long-running processes are cost-effective on EC2")
        
        elif best_service == 'ecs':
            if req.scaling_requirements == "aggressive":
                reasoning_parts.append("- Container orchestration excels at aggressive scaling")
            if 5 < req.execution_time_minutes < 120:
                reasoning_parts.append("- Medium-duration workloads fit ECS sweet spot")
            reasoning_parts.append("- Balanced approach between serverless and infrastructure management")
        
        return '\n'.join(reasoning_parts)


def main():
    """Example usage of the decision engine"""
    engine = AWSDecisionEngine()
    
    # Example workload scenarios
    scenarios = [
        {
            'name': 'API Gateway Backend',
            'requirements': WorkloadRequirements(
                execution_time_minutes=0.5,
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
        },
        {
            'name': 'Machine Learning Training',
            'requirements': WorkloadRequirements(
                execution_time_minutes=180,
                memory_mb=16384,
                cpu_intensive=True,
                stateful=True,
                concurrent_requests=1,
                predictable_traffic=True,
                startup_time_sensitive=False,
                cost_priority=6,
                maintenance_preference=5,
                scaling_requirements="none"
            )
        },
        {
            'name': 'Microservice Application',
            'requirements': WorkloadRequirements(
                execution_time_minutes=30,
                memory_mb=2048,
                cpu_intensive=False,
                stateful=False,
                concurrent_requests=500,
                predictable_traffic=True,
                startup_time_sensitive=True,
                cost_priority=7,
                maintenance_preference=7,
                scaling_requirements="aggressive"
            )
        }
    ]
    
    print("AWS Service Decision Engine - Example Scenarios\n")
    print("=" * 60)
    
    for scenario in scenarios:
        print(f"\nScenario: {scenario['name']}")
        print("-" * 40)
        
        recommendation = engine.recommend_service(scenario['requirements'])
        
        print(f"Recommended Service: {recommendation['recommended_service'].upper()}")
        print(f"Confidence Score: {recommendation['confidence_score']}/100")
        print(f"\nReasoning:")
        print(recommendation['reasoning'])
        
        print(f"\nDetailed Scores:")
        for service, data in recommendation['all_scores'].items():
            print(f"  {service.upper()}: {data['total_score']}/100")
        
        print("\n" + "=" * 60)


if __name__ == "__main__":
    main()