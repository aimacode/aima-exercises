---
Name: Alizada111
---
۱. شبه‌کد عامل مبتنی بر هدف (Goal-Based Agent)
این عامل با توجه به وضعیت فعلی محیط و هدفی که باید به آن برسد تصمیم‌گیری می‌کند. ابتدا وضعیت را بررسی می‌کند و سپس عملی را انتخاب می‌کند که به رسیدن به هدف کمک کند.
function GOAL-BASED-AGENT(percept):
    state = UPDATE-STATE(percept)
    if GOAL-ACHIEVED(state):
        return NO-OP
    actions = POSSIBLE-ACTIONS(state)
    for each action in actions:
        predict the result of action
    choose an action that moves toward the goal
    return action

۲. شبه‌کد عامل مبتنی بر مطلوبیت (Utility-Based Agent)
این عامل چندین عمل ممکن را بررسی می‌کند و با توجه به میزان مطلوبیت هر نتیجه بهترین گزینه را انتخاب می‌کند.
function UTILITY-BASED-AGENT(percept):
    state = UPDATE-STATE(percept)

    actions = POSSIBLE-ACTIONS(state)
    best_action = null
    best_utility = -infinity
    for each action in actions:
        result = PREDICT-RESULT(state, action)
        utility = CALCULATE-UTILITY(result)
        if utility > best_utility:
            best_utility = utility
            best_action = action
    return best_action

تفاوت دو عامل
1.	عامل مبتنی بر هدف فقط بررسی می‌کند که کدام عمل به رسیدن به هدف کمک می‌کند.
2.	عامل مبتنی بر مطلوبیت علاوه بر هدف، میزان سود و ارزش هر نتیجه را هم بررسی می‌کند و گزینه‌ای را انتخاب می‌کند که مطلوبیت بیشتری داشته باشد.
