#!/usr/bin/env python3
"""
Interactive CLI for AWS Service Decision Engine
Allows users to input their requirements and get recommendations
"""

import argparse
import json
from decision_engine import AWSDecisionEngine, WorkloadRequirements


def interactive_mode():
    """Interactive CLI mode for gathering requirements"""
    print("AWS Service Decision Engine - Interactive Mode")
    print("=" * 50)
    print("Please answer the following questions about your workload:\n")
    
    try:
        # Gather requirements interactively
        execution_time = float(input("Expected execution time (minutes): "))
        memory_mb = int(input("Memory requirements (MB): "))
        
        cpu_intensive = input("Is this CPU-intensive? (y/n): ").lower().startswith('y')
        stateful = input("Does it require persistent state? (y/n): ").lower().startswith('y')
        
        concurrent_requests = int(input("Expected concurrent requests: "))
        predictable_traffic = input("Is traffic predictable? (y/n): ").lower().startswith('y')
        startup_sensitive = input("Is startup time critical? (y/n): ").lower().startswith('y')
        
        cost_priority = int(input("Cost priority (1-10, 10=critical): "))
        maintenance_pref = int(input("Maintenance preference (1-10, 10=minimal): "))
        
        print("\nScaling requirements:")
        print("1. None")
        print("2. Moderate") 
        print("3. Aggressive")
        scaling_choice = input("Choose (1-3): ")
        scaling_map = {"1": "none", "2": "moderate", "3": "aggressive"}
        scaling = scaling_map.get(scaling_choice, "moderate")
        
        # Create requirements object
        requirements = WorkloadRequirements(
            execution_time_minutes=execution_time,
            memory_mb=memory_mb,
            cpu_intensive=cpu_intensive,
            stateful=stateful,
            concurrent_requests=concurrent_requests,
            predictable_traffic=predictable_traffic,
            startup_time_sensitive=startup_sensitive,
            cost_priority=cost_priority,
            maintenance_preference=maintenance_pref,
            scaling_requirements=scaling
        )
        
        # Get recommendation
        engine = AWSDecisionEngine()
        recommendation = engine.recommend_service(requirements)
        
        # Display results
        print("\n" + "=" * 50)
        print("RECOMMENDATION")
        print("=" * 50)
        print(f"Service: {recommendation['recommended_service'].upper()}")
        print(f"Confidence: {recommendation['confidence_score']}/100")
        print(f"\n{recommendation['reasoning']}")
        
        print(f"\nAll Scores:")
        for service, data in recommendation['all_scores'].items():
            print(f"  {service.upper()}: {data['total_score']}/100")
            
    except (ValueError, KeyboardInterrupt):
        print("\nInvalid input or interrupted. Exiting.")
        return


def json_mode(json_file):
    """Process requirements from JSON file"""
    try:
        with open(json_file, 'r') as f:
            data = json.load(f)
        
        requirements = WorkloadRequirements(**data)
        engine = AWSDecisionEngine()
        recommendation = engine.recommend_service(requirements)
        
        print(json.dumps(recommendation, indent=2))
        
    except FileNotFoundError:
        print(f"Error: File '{json_file}' not found.")
    except json.JSONDecodeError:
        print(f"Error: Invalid JSON in '{json_file}'.")
    except TypeError as e:
        print(f"Error: Invalid requirements format - {e}")


def create_sample_json():
    """Create a sample JSON requirements file"""
    sample_requirements = {
        "execution_time_minutes": 5.0,
        "memory_mb": 1024,
        "cpu_intensive": False,
        "stateful": False,
        "concurrent_requests": 200,
        "predictable_traffic": True,
        "startup_time_sensitive": True,
        "cost_priority": 7,
        "maintenance_preference": 8,
        "scaling_requirements": "moderate"
    }
    
    with open('sample_requirements.json', 'w') as f:
        json.dump(sample_requirements, f, indent=2)
    
    print("Created 'sample_requirements.json' with example requirements.")


def main():
    parser = argparse.ArgumentParser(
        description="AWS Service Decision Engine CLI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python decision_engine_cli.py                    # Interactive mode
  python decision_engine_cli.py -j requirements.json  # JSON mode
  python decision_engine_cli.py --sample           # Create sample JSON
        """
    )
    
    parser.add_argument(
        '-j', '--json',
        help='JSON file with workload requirements'
    )
    
    parser.add_argument(
        '--sample',
        action='store_true',
        help='Create a sample requirements JSON file'
    )
    
    args = parser.parse_args()
    
    if args.sample:
        create_sample_json()
    elif args.json:
        json_mode(args.json)
    else:
        interactive_mode()


if __name__ == "__main__":
    main()