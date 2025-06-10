from python_utils import fsm

def test_events_present():

    class TestFSM(fsm.FSM):
        _FSM_EVENTS = ['event1', 'event2']

    assert hasattr(TestFSM, '_event1')
    assert hasattr(TestFSM, '_event2')

def test_initial_state(mocker):

    class TestFSM(fsm.FSM):
        _FSM_INITIAL_STATE = 'state1'
        _state1__enter = mocker.stub()

    testfsm = TestFSM()

    assert testfsm._fsm_get_state() == 'state1'
    TestFSM._state1__enter.assert_called_once_with()

def test_set_state(mocker):

    class TestFSM(fsm.FSM):
        _FSM_INITIAL_STATE = 'state1'
        _state2__enter = mocker.stub()

    testfsm = TestFSM()
    testfsm._fsm_set_state('state2', 123, abc=456)

    assert testfsm._fsm_get_state() == 'state2'
    TestFSM._state2__enter.assert_called_once_with(123, abc=456)

def test_event(mocker):

    class TestFSM(fsm.FSM):
        _FSM_EVENTS = ['event1']
        _FSM_INITIAL_STATE = 'state1'
        _state1__event1 = mocker.stub()

    testfsm = TestFSM()
    testfsm._event1(123, abc=456)

    TestFSM._state1__event1.assert_called_once_with(123, abc=456)

