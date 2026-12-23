from server import list_coaches, get_coach, consult_coach, record_feedback, load_coaches

#first test, list_coaches. need to test that it lists every coach in the load_coaches dict, no more and no less
def test_list_coaches():
    results = list_coaches() #get the result of calling the tool
    true_results = load_coaches() #what the result should look like
    results_IDs = [result["id"] for result in results] #list of ids from results
    true_results_IDs = list(true_results.keys()) #list of ids from true results
    assert results_IDs == true_results_IDs #comparing the lists of ids