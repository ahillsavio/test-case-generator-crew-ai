from crewai import Task
from crewai import Agent


def create_requirement_analysis_task(agent: Agent, requirement: str) -> Task:
    return Task(
        description=(
            f"""
                **Task**: Analyze Software Requirement and Extract as Structured Components
                **Description**: Analyze the software requirement given by the user and break it down into its structured components.
                    as defined below. Do not stray away from the given format.
                    Break it down clearly into:
                    - Actor
                    - Action
                    - Object
                    - Conditions
                    - Constraints
                
                **Parameters**:
                - Requirement: {requirement}     
            """
        ),
        expected_output=(
            f""""
                The ouput must be in STRICT JSON format.
                
                Must have all the fields defined in the description.
            """
        ),
        agent=agent,
    )

