from dataclasses import dataclass


class States:
    MAIN: str = 'MAIN'
    ADD_PR: str = 'ADD_PR'
    ADD_TEAM_NAME = 'ADD_TEAM_NAME'
    ADD_TEAM_CODE = 'ADD_TEAM_CODE'
    SAVE_TEAM_NAME = 'SAVE_TEAM_NAME'
    SAVE_TEAM_CODE = 'SAVE_TEAM_CODE'
