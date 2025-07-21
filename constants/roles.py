from dataclasses import dataclass


@dataclass
class Roles:
    ADMIN: str = 'ADMIN'
    NEW: str = 'NEW'
    BACK: str = 'BACK'
    FRONT: str = 'FRONT'
    TESTER: str = 'TESTER'
    ANALYTIC: str = 'ANALYTIC'
