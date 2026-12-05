#Traffic light System

class TrafficLight:

    def __init__(self):

        #The states that the dfa has
        self.states = {"Red", "Yellow", "Green", "Emergency_Active", "Emergency_Cleared"}

        #Other variables in the dfa
        self.alphabet = {"timer", "sensor", "emergency_trigger", "emergency_clear"}

        #The starting state is going to be red
        self.initialState = "Red"

        #The accepting states that are in the dfa
        self.acceptingStates = {"Red", "Green", "Emergency_Active"}

        #Transition table for the dfa
        self.transitions = {
            "Red": {
                "timer": "Green",
                "sensor": "Green",
                "emergency_trigger": "Emergency_Active",
                "emergency_clear": "Red"
            },

            "Green": {
                "timer": "Yellow",
                "sensor": "Green",
                "emergency_trigger": "Emergency_Active",
                "emergency_clear": "Green"
            },

            "Yellow": {
                "timer": "Red",
                "sensor": "Yellow",
                "emergency_trigger": "Emergency_Active",
                "emergency_clear": "Yellow"
            },

            "Emergency_Active": {
                "timer": "Emergency_Active",
                "sensor": "Emergency_Active",
                "emergency_trigger": "Emergency_Active",
                "emergency_clear": "Red"
            },

            "Emergency_Cleared": {
                "timer": "Red",
                "sensor": "Emergency_Active",
                "emergency_trigger": "Emergency_Active",
                "emergency_clear": "Emergency_Cleared"
        }
    }
    




