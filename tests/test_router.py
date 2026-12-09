from agent.router import route


def test_deploy_intent():
    assert route("Please deploy the bot") == "deploy"


def test_status_intent():
    assert route("Is the service up?") == "status"


def test_unknown_goes_to_fallback():
    assert route("banana") == "fallback"

def test_rollback_phrase():
    assert route("please roll back") == "rollback"


def test_rollback_beats_deploy():
    assert route("undo the last deploy") == "rollback"


def test_down_is_still_status():
    assert route("the site is down") == "status"
