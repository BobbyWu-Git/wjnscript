"""Use the standard seeded shuffle with the frozen, unchanged sender and reader tasks."""
import random
import r32_trial
import r32_judge
if __name__=='__main__':
    r32_trial.random=random
    r32_trial.freeze()
    r32_trial.run()
    r32_judge.grade()
