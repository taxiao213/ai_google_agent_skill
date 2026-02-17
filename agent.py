# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Example agent demonstrating the use of SkillToolset."""

import pathlib
from google.adk.agents import Agent
from google.adk.tools import skill_toolset
from .skill_loader import load_skill_from_dir

roadTrip_skill = load_skill_from_dir(
    pathlib.Path(__file__).parent / "skills" / "roadTrip"
)

my_skill_toolset = skill_toolset.SkillToolset(
    skills=[roadTrip_skill]
)

root_agent = Agent(
    name="demo_agent",
    model="gemini-2.5-flash",
    description=(
        "Agent to answer questions about the road trip"
    ),
    instruction=(
        "You are a helpful agent who can answer user questions about the road trip."
    ),
    tools=[my_skill_toolset]
)