import server
from server import list_coaches, get_coach, consult_coach, record_feedback, load_coaches
import pytest 
from mcp.server.mcpserver.exceptions import ToolError



#need to test that it lists every coach in the load_coaches dict, no more and no less
def test_list_coaches():
    results = list_coaches() #get the result of calling the tool
    true_results = load_coaches() #what the result should look like
    results_IDs = [result["id"] for result in results] #list of ids from results
    true_results_IDs = list(true_results.keys()) #list of ids from true results
    assert results_IDs == true_results_IDs #comparing the lists of ids

#need to test to make sure that get_coach gets the correct id
def test_get_coaches():
    result = get_coach("strength") #call get_coach using strength as an example. returns a dict of full profile
    ID = result["id"]  #get only the id from the dict
    assert ID == "strength" #making sure the id is actually strength

#need to test to make sure that it raises an error when coach is invalid
def test_get_coaches_invalid_ID():
    with pytest.raises(ToolError):
        get_coach("powerlifting")

#need to test whether the brief includes the program
def test_consult_coach_has_program():
    brief = consult_coach("strength", "Squat 3 x 6 at 155")
    assert "Squat 3 x 6 at 155" in brief

#need to test whether the brief has all the principles
def test_consult_coach_has_principles():
    brief = consult_coach("hypertrophy", "Bench 4 x 8 at 120")
    #need to make sure that the brief has the principles in each profile
    profile = get_coach("hypertrophy") #get full profile
    principles = profile["principles"] #get just the principles
    for principle in principles:
        assert principle["name"] in brief

#need to test whether the it raises an error when program is empty
def test_consult_coach_empty_program():
    with pytest.raises(ToolError):
        consult_coach("strength", "") #empty file

    with pytest.raises(ToolError):
        consult_coach("strength", "   ") #file with spaces

#need to make sure that record feedback actually stores the feedback and stores the test feedback in a separate file, not the real feedback.jsonl
#tmp_path - provides a temporary directory for each test function
#monkeypatch - a way to change or add to existing code while a program is running wihtout actually editing the original code files
def test_record_feedback_saves_text(tmp_path, monkeypatch):
    test_feedback_file = tmp_path / "test_feedback.txt"  #creates a file path pointing to test_feedback, temporary
    monkeypatch.setattr(server, "FEEDBACK_FILE", test_feedback_file) #temporary replaces the FEEDBACK_FILE var inside the server with test_feedback_file, just for this test
    server.record_feedback("strength", "needs more calf work", 4, "meh")
    assert "needs more calf work" in test_feedback_file.read_text()

#need to test whether it raises an error when rating is invalid
def test_record_feedback_invalid_rating():
    with pytest.raises(ToolError):
        record_feedback("strength", "text", 6, "meh") #checks when rating exceeds 5
    with pytest.raises(ToolError):
        record_feedback("strength", "text", 0, "meh") #checks when rating is below 1


