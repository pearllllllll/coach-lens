**This is my research and progress tracker**

---------------------------------------------------

Research before building: 

**What is MCP (Model Context Protocol):**

Connects AI applications to external systems
AI applications can connect to data sources, tools, and workflows, letting them access information and perform tasks
How MCP benefits:
Devs - saves them time 
AI applications/agents - gives them access to a lot of data so they can continue improving
users - automates their tasks for them, making it easier


**Tool Use with Claude:**
Tool use lets Claude call functions that you define or that Anthropic already provides. 
Determines whether to call a tool based on user’s request and tools description
example using a web search tool that anthropic runs:
client = anthropic.Anthropic()
response = client.messages.create(
    model="claude-opus-5-5",
    max_tokens=4096,
    tools=[{"type": "web_search_20260209", "name": "web_search"}],
    messages=[{"role": "user", "content": "What is the latest on the Mars rover?"}],
)
print(response.content)

Client tools (user or anthropic defined): run in your application. your code runs the operation and sends back a tool_result
Server tools: run on anthropics infrastructure. you see the results directly without handling execution. 
ex. web_search, web_fetch

When Claude uses tools:
With the default too, Claude determines each time whether to use a tool or respond directly. 
If it decides that the task applies to the tool’s capability, then it uses the tool. Otherwise, it responds directly

Or, you can tell claude to always use a tool before responding, or to have it use its judgement first on whether a tool is needed


**Building Effect Agents (Anthropic):**

Workflows vs Agents
Workflows - are systems where LLMS and tools are planned through predefined code paths
Agents - are systems where LLMs dynamically direct their own processes and tool usage, 
          maintaining control over how they accomplosh tasks

If your LLM has more complexity, heres how to determine which to use:
workflows: offer predictability and consistency for defined tasks
agents: when flexibility and model-driven decision-making is needed at scale

Augmented LLM

Workflow: Prompt Chaining
Prompt chaining breaks down a task into a sequence of steps, where each LLM call processes 
the input of the previous one
Use in sutations when task can be easily broken down into parts

Workflow: Routing
Classifies an input and directs it to a follow up task. Separation of concerns and building more specialized prompts
Use for complex tasks where there are specific categories that should be handled separately

Workflow: Parallelization (What I need for this project)
Working simultaneously on a task in two variations:
- Sectioning: breaking a task into independent subtasks that run in parallel
- Voting: Running the same task multiple times to get different outputs
Use when divided subtasks can be run at the same time, or when you need multiple perspectives (What I need for this project)

Workflow: Orchestrator-workers
A central LLM breaks down tasks, delegates them to worker LLMs and then synthesizes their results
Use for complex tasks when you cnat predict the subtasks needed

Workflow: Evaluator-optimizer
One LLM call generates a response while another provides evaluation and feedback in a loop
Use when we have clear evaluation criteria and when refining iteratively is good


Agents
Begin their work with a command from user. Once task is clear, the agent plans and operates by itself, asking user for clarification
if needed. During the exection, its important for the agent to check in with the environment at each step to 
asses its progress. 

Use agents for open ended problems where you cant predict the required number of steps

Resources:
https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro
https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview
https://www.anthropic.com/research/building-effective-agents

-------------------------------------------------------

**Building:**

- created the pyproject.toml file (configuration file, stores metadata, dependencies, etc)
- installed MCP Python SDK (Python library for building servers and clients that use MCP)
- created server.py (backend entry point for Python app, gets network requests from client and sends back response)

Resources:
https://modelcontextprotocol.io/docs/2026-07-28/develop/build-server 

coach profiles:
- wrote three coach profiles in json using claude-written schema, asking claude code to analyze research papers and draft the schema for each one.
- each file for each coach includes id, name, lens, source, principles, questions, red flags, and how to critque.
- Used json files so that others can edit them too, such as the coaches themselves if they want to change anything
- If a coach is added later, that just means adding another file
- Principle: what the coach believes
- Quetion: What they ask to check it
- Red Flag: The actual sign that the principle is being broken 

Added tools:
- added list_coaches get_coach tools and load_coaches function
- load_coaches: reads each coach profile into a dict and returns the dict. The keys are string ids and the values are dict profiles. 
- list_coaches: lists the coaches and returns a list of dicts
- get_coach: gets one specific coaches full profile. Throws error if invalid coach.

Added main tool: consult_coach
- builds a review brief for one coach by having agent write the reivew
Brief: the instructions. Includes what the coach cares about, always asks, hates. Server makes it by getting the text from the json file
Review: The actual critique after reading the brief. ex. Your program has no rest day, which is an important pricniple. Change thursday to a rest day.

Flow: Calude asks for brief, reads it, then writes the review

Server doesnt call an LLM since Claude is already an LLM. If server also called an AI, there would be two AIs, making it confusing and harder to debug. 

Basically, the server has what the coach cares about (principles, what they ask, hate). The agent applies them to the program. 

Testing:
Created a program with 8 deliberate flaws hidden:
    - Using the same weights every week
    - 30 sets of back and
      no calf work
    - no work is made to measure the muscle size itself
    - rigorous training
      schedule with no rest days
    - programs skipped sometimes
    - protein goal is sub
      50grams
    - all protein is consumed in one big dinner
    - minimal carbs are eaten

 Ran program to see how many flaws were caught:

 Run 1 (with server):
 - Biggest problems are too little protein and weights not increasing
 - All coaches agree protein is too low, carbs need to be consumed, plan is too fixed, tracking isn't adequate, back work is too much, missed lifts
 - Proposed changes (summarized):
    - get protein to 115-125g a day, spread over 3-4 meals (nutrition, strength)
    - Add weight when completing reps with good form and log weights (hypertrophy, strength)
    - Stop Sunday sprints, rest instead (strength)
    - Eat carbs (nutrition, strength)
    - 30 sets to 20, add 6 sets of calf raises (hypertrophy, strength)
  
What it didnt catch: programs are missed

Run 2 (with server):
- Biggest problems are 45g of protein and weights dont go up
- All coaches agree dont start over, 45g of protein is way too low, carbs under 50g dont fit this much training, 195 by end of month is unlikely, check marks arent enough to log
- Proposed changes (summarized):
    - Get protein to about 130g a day and spread out (nutrition, strength)
    - Add weight when every rep is done with good form (strength)
    - Make sunday a full rest day (strength)
    - Eat carbs by swapping some of oil, butter, and mayo (nutrition, strength)
    - Reschedule missed lifts and log the work (strength, hypertrophy)
 
  What it didnt catch: nothing, caught all flaws
 
Run 3 (without server, plain prompt):
- 45g of protein is too low. aim for 130-165g a day spread over 4 meals
- low carbs doesnt work for this training.
- Zero rest days, make sundays off
- Nothing progresses. When you hit every set and rep with good form, progress
- Too much back, gaps in other places. drop to 20 and add calf raises, nordics, neck work
- Missed lifts and tracking. Make up missed lifts and log weights and reps
- Weight goal: dont rush to hit 195 in 12 weeks, will take longer

- What it didn't catch: nothing, caught all flaws

Verdict: It caught the majority of the flaws, except for the missed programs one in the first run. I will change the strength coach profile to include a question on whether the person shows up to their sessions consistently, and if not, are they doing something to make up for it?


Feedback tool:
- Added tool that records user rating of a coach's feedback from 0-5.
- Works successfully

Added a lifter.json file that has principles, questions, and red flads based on my personal experience as a lifter. Asked claude to interview me about my personal experience and advice, then wrote lifter.json based on that. 

To test lifter.json:
- created another sample program with deliberate flaws: student_program.md and ran the lifter coach profile.
- flaws:
  - leg extension went from 40->100 in 6 weeks.
  - pullups and pulldowns 3x a week. negatives getting worse, sore elbows
  - 9 exercises x 4 sets on every pull day
  - legs only once a week even though glutes are goal
  - no rest days
  - no warm up or cool down
  - skip hip thrust and rdl when short on time, keeps isolations
  - restarts whole program after bad week
  - panics over different gyms pulldown machine
  - tracks weights in head and only checks progress in mirror
  - 65g of protein at 130 lb.
 
Flaws it caught:
- dont ego lift, light weight and slow reps
- dont overtrain, cut down pull 
- build pull ups with pulldowns
- frequencey should be at least twice a week, especially if a muscle group is your main goal
- hit protein goal, aim for 91-130g
- if short on time, keep compounds and skip isolations
- do a proper warm up
- know what each exercise's purpose is
- machine weight varies in different gyms, so dont worry about that. match effort
- one bad week is okay, dont restart. continue where you left off
- track lifts and take photos

It caught every flaw!


Add README
- added readme file with necessary information
- just need to record video and add screenshot to it

------------------------------------------------------------

**After building**

What I learned:
- I learned that the server creates the brief, and the agent does the reasoning, returning a human-readable review. 
- I learned how to get information (3 coaches principles) and structure it in a json file so the server can refer to it and send it to the agent to produce a result
- I learned how to utilize claude code to help me write the tools and understand what each line does

Challenges: 
- Getting started. Being new to this made it daunting for me, but once I actually started, it was really fun to build something from scratch that accomplishes a goal. It was difficult to know where to being, never having done it before, so having claude help me was very useful

What the test evaluation showed me: 
- On 8 deliberate flaws, the panel caught 7 in the first run, and all in the second. A plain prompt without the panel caught all of the flaws, so they were both pretty close.
- This shows that Claude already knows the coaching principles, so only including public sources doesn't add much.
- So, the value should come from information that isn't available online, like my own lifting advice.
- Next, I would probably add profiles that are built from actual coach interviews

Future plans:
- I would like to build profiles from actual interviews with real coaches, to bring in advice and information that's not yet seen before
- Use the record_feedback ratings to improve the profiles
- I would also like to build a new mcp server that accomplishes a different goal and write all of the files completely from scratch, now that I have a good idea of how to create it and test it.
  

-----------------------------------------
***Version 2 - Adding On and Improving Coach lens***

Currently, the server hands Claude instructions and trusts whatever comes back. 
In Version 2, the server will also check the work. 

First, background research:

**pytest**: framework that makes it easy to write small, readable tests
  - assert: checks whether the condition is true or false.
  - AssertionError: error thrown when an assertion evaluates to false. it tells you what to fix in your code

**pydantic**: python library for data validation and parsing. Makes sure that data/information matches the format and types you expect before your code uses it
    - Basic Model Usage:
        - from pydantic import BaseModel
          class User(BaseModel):
              id: int
              name: str = "pearl t"
    - Error handling: pydantic will raise a ValidationError exception whenever it finds an error in the data. only a single exception will be raised, no matter how many errors were found. that one error will have info about all the errors and how they happened

**MCP Python SDK Testing**: 
- async: defines asynchronous function
- await: pauses your function until the SDK's API request finishes

**Evals for AI Agents**:
- an evaluation (eval) is a test for an AI system. You give an AI an input, then apply grading logic to its output to measure success.
- single turn evaluations: a prompt, response, and grading logic

agent evaluatiions: agents use tools across many turns, modifying state and adapting as they go. Models can also find solutions that pass the limits of the evals. So, it could find a better solution even though it 'fails' the evaluation.
    - task (problem/test case): single test with defined inputs and success criteria
    - trial: each attempt at a task. run multiple trials for more consistent output
    - grader: logic that scores some aspect of the agent's performance. can have multiple graders, each with multiple assertions
    - transcript (trace/trajectory): complete record of a trial (including outputs, tool calls, reasoning, intermediate results, etc)
    - outcome: final state in the environment at the end of the trial
    - evaluation harness: runs evals end to end. provides instructions and tools, runs tasks, records all the steps, grades outputs, and combines results
    - agent harness (scaffold): system that enables a model to act as an agent
    - evaluation suite: collection of tasks designed to measure capabilities or behaviors

resources:
https://www.youtube.com/watch?v=EgpLj86ZHFQ 
https://pydantic.dev/docs/validation/latest/concepts/models/ 
https://py.sdk.modelcontextprotocol.io/get-started/testing/#basic-usage 
https://www.anthropic.com/research/demystifying-evals-for-ai-agents 


Now, I'm going to test the four current tools

- ran uv add --dev pytest

first test: test_list_coaches to make sure that list_coaches lists exactly every coach in the load_coaches dict, no more and no less

second test = test_get_coaches to make sure that get_coach gets the correct id

third test = test_get_coaches_invalid_ID to make sure that it returns an error with an invalid id

fourth test = test_consult_coaches_has_program to make sure that the brief includes the program

fifth test = test_consult_coach_has_principles to make sure that the brief has all the principles

sixth test = test_consult_coach_empty_program to make sure it raises an error when program is empty

seventh test = test_record_feedback_saves_text(tmp_path, monkeypatch) to make sure that record feedback actually stores the feedback and stores the test feedback in a separate file

eigth test = test_record_feedback_invalid_rating to make sure that it raises an error with an invalid rating

Since the tests only run when I manually run them, im going to set up continuous integration in github actions

Added CI, so tests will run every time now


Next step: pydantic models

pydantic model - defines a strict data structure using python type hints. enforces the types at runtime, automatically validating and converting data

checks:
- sets per muscle
- muscles that never get trained
- rest days
- progression (how the lifts get harder over time)
- protein based on bodyweight

these are the main checks (for now) because they have definite answers and we can put mistakes on purpose to test it. 

model outline: 

Program
* body weight: number
* how long: number
* protein: number



Day: text
what im doing on that day: text

exercise:
exercise name: text
main muslce; text
sets: number
reps: text?
weight: number or blank value for bodyweight exercises


this is how im dividing each muscle group: ["lats", "upper back", "rear delts", "lower back", "side delts", "front delts", "chest", "triceps", "biceps", "forearm", "core", "quads", "glutes", "hamstrings", "calves"]


