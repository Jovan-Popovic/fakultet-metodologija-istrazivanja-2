from __future__ import annotations

import numpy as np
import pandas as pd
import pytest

from mi2analysis.data import add_derived_columns

_TRUST_VALUES = [
    "Highly distrust",
    "Somewhat distrust",
    "Neither trust nor distrust",
    "Somewhat trust",
    "Highly trust",
]
_COMPLEXITY_VALUES = [
    "Very poor at handling complex tasks",
    "Bad at handling complex tasks",
    "Neither good or bad at handling complex tasks",
    "Good, but not great at handling complex tasks",
    "Very well at handling complex tasks",
]
_ROLES = [
    "Architect, software or solutions",
    "Developer, back-end",
    "Developer, full-stack",
    "Developer, front-end",
    "DevOps engineer or professional",
    "Engineering manager",
]


@pytest.fixture
def synthetic_survey() -> pd.DataFrame:
    """A small synthetic survey frame mimicking the real column layout."""
    rng = np.random.default_rng(0)
    size = 240
    frame = pd.DataFrame(
        {
            "AIAcc": rng.choice(_TRUST_VALUES, size),
            "AIComplex": rng.choice(_COMPLEXITY_VALUES, size),
            "DevType": rng.choice(_ROLES, size),
            "WorkExp": rng.integers(0, 30, size),
            "AISelect": rng.choice(
                ["Yes, I use AI tools daily", "No, and I don't plan to"], size
            ),
            "AISent": rng.choice(["Favorable", "Unfavorable"], size),
            "OrgSize": rng.choice(
                ["20 to 99 employees", "10,000 or more employees"], size
            ),
            "AIFrustration": "AI solutions that are almost right, but not quite",
            "AIToolCurrently partially AI": "Writing code",
            "AIToolCurrently mostly AI": "Search for answers",
            "AIToolPlan to partially use AI": "Testing code",
            "AIToolPlan to mostly use AI": "Project planning",
            "AIToolDon't plan to use AI for this task": "Deployment and monitoring",
            "AIAgents": rng.choice(
                ["Yes, I use AI agents at work daily", "No, and I don't plan to"], size
            ),
            "AIAgentImpactStrongly agree": "AI agents have increased my productivity.",
            "AIAgentImpactSomewhat agree": "AI agents have improved the quality of my code.",
            "AIAgentImpactNeutral": "",
            "AIAgentImpactSomewhat disagree": "",
            "AIAgentImpactStrongly disagree": "",
            "AIAgentChallengesStrongly agree": "I am concerned about the accuracy of the information provided by AI agents.",
            "AIAgentChallengesSomewhat agree": "The cost of using certain AI agent platforms is a barrier.",
            "AIAgentChallengesNeutral": "",
            "AIAgentChallengesSomewhat disagree": "",
            "AIAgentChallengesStrongly disagree": "",
            "AIHuman": "When I don’t trust AI’s answers;When I want to fully understand something",
        }
    )
    return add_derived_columns(frame)
