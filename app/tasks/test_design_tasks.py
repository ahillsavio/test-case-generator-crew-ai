from crewai import Task
from crewai import Agent


def create_test_design_task(agent: Agent) -> Task:
    return Task(
        description=(
            f"""
                **Task**: Design Comprehensive Test Cases from Structured Requirement Analysis
                **Description**: Based on the structured requirement analysis provided, design comprehensive
                    test cases that cover both positive and negative scenarios. Each test case should be clearly defined with a 
                    title, preconditions, detailed steps, and expected results. The test cases should be designed to thoroughly validate 
                    the functionality described in the requirement, ensuring that all aspects of the requirement are tested effectively.
                
                **Parameters**:
                - Structured Requirement Analysis: The output from the requirement analysis task, which includes clearly defined components 
                    such as actor, action, object, conditions, and constraints. Use this structured information to inform your test case design.
            """
        ),
        expected_output=(
            "Strict JSON structured test cases that cover both positive and negative scenarios."
        ),
        agent=agent,
    )
