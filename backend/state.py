from typing import TypedDict

class AutopsyState(TypedDict, total=False):
    idea: str # original user input
    logic_attack: str # output from Logic Attacker
    numbers_attack: str # output from Numbers Destroyer
    blindspot_attack: str # output from Blind Spot Hunter
    reality_attack: str # output from Reality Check Agent
    judge_verdict: str # final verdict from Judge
    survivability_score: int # 0-100 score extracted from judge output
    api_key: str # user's custom API key
