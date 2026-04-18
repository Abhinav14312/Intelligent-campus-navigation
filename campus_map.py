campus = {

    "GATE": {
        "CB": {"time": 3, "crowd": 3}
    },

    "CB": {
        "GATE": {"time": 3, "crowd": 3},
        "AB1": {"time": 4, "crowd": 4},
        "AB2": {"time": 4, "crowd": 4}
    },

    "AB1": {
        "CB": {"time": 4, "crowd": 4},
        "MH1": {"time": 3, "crowd": 2},
        "MH5": {"time": 3, "crowd": 2},
        "GROUND2": {"time": 2, "crowd": 2}
    },

    "AB2": {
        "CB": {"time": 4, "crowd": 4},
        "ROCK": {"time": 3, "crowd": 3}
    },

    "ROCK": {
        "AB2": {"time": 3, "crowd": 3},
        "GROUND": {"time": 4, "crowd": 2}
    },

    "GROUND": {
        "ROCK": {"time": 4, "crowd": 2},
        "FOOD": {"time": 3, "crowd": 5},
        "LH2": {"time": 4, "crowd": 3},
        "AB1": {"time": 6, "crowd": 3}
    },

    "GROUND2": {
        "AB1": {"time": 2, "crowd": 2},
        "MH5": {"time": 2, "crowd": 2}
    },

    "FOOD": {
        "GROUND": {"time": 3, "crowd": 5},
        "LH3": {"time": 3, "crowd": 2},
        "MH3": {"time": 5, "crowd": 3}
    },

    "LH3": {
        "FOOD": {"time": 3, "crowd": 2},
        "LH1": {"time": 2, "crowd": 1}
    },

    "LH1": {
        "LH3": {"time": 2, "crowd": 1},
        "LH2": {"time": 3, "crowd": 1}
    },

    "LH2": {
        "LH1": {"time": 3, "crowd": 1},
        "GROUND": {"time": 4, "crowd": 3}
    },

    "MH3": {
        "FOOD": {"time": 5, "crowd": 3},
        "MH4": {"time": 2, "crowd": 1},
        "MH6": {"time": 3, "crowd": 2},
        "MH7": {"time": 3, "crowd": 2},
        "MH5": {"time": 4, "crowd": 3}
    },

    "MH4": {
        "MH3": {"time": 2, "crowd": 1}
    },

    "MH6": {
        "MH3": {"time": 3, "crowd": 2}
    },

    "MH7": {
        "MH3": {"time": 3, "crowd": 2}
    },

    "MH1": {
        "AB1": {"time": 3, "crowd": 2},
        "MH5": {"time": 2, "crowd": 1}
    },

    "MH5": {
        "MH1": {"time": 2, "crowd": 1},
        "MH2": {"time": 3, "crowd": 1},
        "MH3": {"time": 4, "crowd": 3},
        "GROUND2": {"time": 2, "crowd": 2}
    },

    "MH2": {
        "MH5": {"time": 3, "crowd": 1}
    }
}