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